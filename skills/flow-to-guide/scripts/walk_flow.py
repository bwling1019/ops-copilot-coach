"""Read a Power Automate cloud flow export and list every step in build order.

Usage:
  python walk_flow.py <export.zip | definition.json> [--flow N] [--json]
  python walk_flow.py --selftest

Input: legacy package .zip, solution .zip, a flow JSON (properties.definition) or a bare
{"triggers":..., "actions":...} object. Output: a Markdown step list (default) or JSON that the
flow-to-guide skill turns into a build guide. Standard library only. Never runs or changes a flow.
"""
import json
import re
import sys
import zipfile

# ---- Names as the designer shows them (connector ops verified against the live catalogue 2026-12-12)
CONNECTORS = {
    "sharepointonline": "SharePoint", "office365": "Office 365 Outlook", "teams": "Microsoft Teams",
    "approvals": "Approvals", "microsoftforms": "Microsoft Forms", "office365users": "Office 365 Users",
    "excelonlinebusiness": "Excel Online (Business)", "onedriveforbusiness": "OneDrive for Business",
    "planner": "Planner", "wordonlinebusiness": "Word Online (Business)", "todo": "Microsoft To Do (Business)",
    "contentconversion": "Content Conversion", "flowpush": "Notifications", "sql": "SQL Server",
    "commondataserviceforapps": "Microsoft Dataverse", "webcontents": "HTTP with Microsoft Entra ID",
}
OPERATIONS = {
    ("sharepointonline", "GetItems"): "Get items", ("sharepointonline", "GetItem"): "Get item",
    ("sharepointonline", "PostItem"): "Create item", ("sharepointonline", "PatchItem"): "Update item",
    ("sharepointonline", "DeleteItem"): "Delete item",
    ("sharepointonline", "GetOnNewItems"): "When an item is created",
    ("sharepointonline", "GetOnUpdatedItems"): "When an item is created or modified",
    ("sharepointonline", "GetOnChangedItems"): "When an item or a file is modified",
    ("sharepointonline", "GetOnNewFileItems"): "When a file is created (properties only)",
    ("sharepointonline", "GetOnUpdatedFileItems"): "When a file is created or modified (properties only)",
    ("sharepointonline", "OnItemSelected"): "For a selected item",
    ("sharepointonline", "OnFileSelected"): "For a selected file",
    ("sharepointonline", "GetFileItems"): "Get files (properties only)",
    ("sharepointonline", "GetFileItem"): "Get file properties",
    ("sharepointonline", "PatchFileItem"): "Update file properties",
    ("sharepointonline", "GetFileContent"): "Get file content",
    ("sharepointonline", "GetFileContentByPath"): "Get file content using path",
    ("sharepointonline", "CreateFile"): "Create file", ("sharepointonline", "UpdateFile"): "Update file",
    ("sharepointonline", "DeleteFile"): "Delete file", ("sharepointonline", "CopyFileAsync"): "Copy file",
    ("sharepointonline", "MoveFileAsync"): "Move file",
    ("sharepointonline", "GetItemChanges"): "Get changes for an item or a file (properties only)",
    ("sharepointonline", "CreateSharingLink"): "Create sharing link for a file or folder",
    ("sharepointonline", "GrantAccess"): "Grant access to an item or a folder",
    ("sharepointonline", "SetApprovalStatus"): "Set content approval status",
    ("office365", "SendEmailV2"): "Send an email (V2)",
    ("office365", "SharedMailboxSendEmailV2"): "Send an email from a shared mailbox (V2)",
    ("office365", "OnNewEmailV3"): "When a new email arrives (V3)",
    ("office365", "SharedMailboxOnNewEmailV2"): "When a new email arrives in a shared mailbox (V2)",
    ("office365", "GetEmailsV3"): "Get emails (V3)", ("office365", "GetEmailV2"): "Get email (V2)",
    ("office365", "ReplyToV3"): "Reply to email (V3)", ("office365", "ForwardEmail_V2"): "Forward an email (V2)",
    ("office365", "MoveV2"): "Move email (V2)", ("office365", "Flag_V2"): "Flag email (V2)",
    ("office365", "MarkAsRead_V3"): "Mark as read or unread (V3)",
    ("office365", "GetAttachment_V2"): "Get Attachment (V2)",
    ("office365", "SendMailWithOptions"): "Send email with options",
    ("teams", "PostMessageToConversation"): "Post message in a chat or channel",
    ("teams", "PostCardToConversation"): "Post card in a chat or channel",
    ("teams", "PostCardAndWaitForResponse"): "Post adaptive card and wait for a response",
    ("teams", "UpdateCardInConversation"): "Update an adaptive card in a chat or channel",
    ("teams", "ReplyWithMessageToConversation"): "Reply with a message in a channel",
    ("teams", "PostMessageToSelf"): "Post a message to myself",
    ("teams", "AtMentionUser"): "Get an @mention token for a user",
    ("teams", "OnNewChannelMessage"): "When a new channel message is added",
    ("approvals", "StartAndWaitForAnApproval"): "Start and wait for an approval",
    ("approvals", "CreateAnApproval"): "Create an approval",
    ("approvals", "WaitForAnApproval"): "Wait for an approval",
    ("microsoftforms", "CreateFormWebhook"): "When a new response is submitted",
    ("microsoftforms", "GetFormResponseById"): "Get response details",
    ("excelonlinebusiness", "GetItems"): "List rows present in a table",
    ("excelonlinebusiness", "AddRowV2"): "Add a row into a table",
    ("excelonlinebusiness", "PatchItem"): "Update a row", ("excelonlinebusiness", "GetItem"): "Get a row",
    ("excelonlinebusiness", "DeleteItem"): "Delete a row",
    ("office365users", "MyProfile_V2"): "Get my profile (V2)",
    ("office365users", "UserProfile_V2"): "Get user profile (V2)",
    ("office365users", "Manager_V2"): "Get manager (V2)",
    ("office365users", "SearchUserV2"): "Search for users (V2)",
}
BUILTIN = {  # type -> (designer name, where to find it)
    "Compose": ("Compose", "Data Operation"), "Query": ("Filter array", "Data Operation"),
    "Select": ("Select", "Data Operation"), "Join": ("Join", "Data Operation"),
    "ParseJson": ("Parse JSON", "Data Operation"),
    "InitializeVariable": ("Initialize variable", "Variables"), "SetVariable": ("Set variable", "Variables"),
    "IncrementVariable": ("Increment variable", "Variables"),
    "DecrementVariable": ("Decrement variable", "Variables"),
    "AppendToArrayVariable": ("Append to array variable", "Variables"),
    "AppendToStringVariable": ("Append to string variable", "Variables"),
    "If": ("Condition", "Control"), "Foreach": ("Apply to each", "Control"), "Until": ("Do until", "Control"),
    "Switch": ("Switch", "Control"), "Scope": ("Scope", "Control"), "Terminate": ("Terminate", "Control"),
    "Wait": ("Delay", "Schedule"),
}
TRIGGER_KIND = {"Button": "Manually trigger a flow", "PowerAppV2": "When Power Apps calls a flow (V2)",
                "Skills": "When an agent calls the flow"}
LABELS = {  # parameter key -> field label in the designer
    "dataset": "Site Address", "table": "List Name", "$filter": "Filter Query", "$orderby": "Order By",
    "$top": "Top Count", "view": "Limit Columns by View", "id": "Id", "folderPath": "Folder",
    "emailMessage/To": "To", "emailMessage/Subject": "Subject", "emailMessage/Body": "Body",
    "emailMessage/Cc": "CC", "emailMessage/Importance": "Importance", "poster": "Post as",
    "location": "Post in", "parameters/method": "Method", "parameters/uri": "Uri",
    "parameters/headers": "Headers", "parameters/body": "Body", "body/body/messageBody": "Adaptive Card",
    "body/body/updateMessage": "Update message", "body/body/recipient/to": "Recipient",
    "body/recipient": "Recipient", "body/messageBody": "Message",
}
CHILD_KEYS = ("actions", "else", "cases", "default")

# Simple references that the designer offers as dynamic content; anything else is typed as an expression.
DYN = [
    (re.compile(r"^triggerBody\(\)\?\['([^']+)'\]$"), lambda m, w: (m.group(1), w.first_trigger())),
    (re.compile(r"^triggerOutputs\(\)\?\['body/([^']+)'\]$"), lambda m, w: (m.group(1), w.first_trigger())),
    (re.compile(r"^outputs\('([^']+)'\)$"), lambda m, w: ("Outputs", m.group(1))),
    (re.compile(r"^body\('([^']+)'\)$"), lambda m, w: ("Body", m.group(1))),
    (re.compile(r"^body\('([^']+)'\)\?\['([^']+)'\]$"), lambda m, w: (m.group(2), m.group(1))),
    (re.compile(r"^items\('([^']+)'\)\?\['([^']+)'\]$"), lambda m, w: (m.group(2), m.group(1))),
    (re.compile(r"^variables\('([^']+)'\)$"), lambda m, w: (m.group(1), "variable " + m.group(1))),
    (re.compile(r"^parameters\('([^'(]+?)(?: \([^)]*\))?'\)$"), lambda m, w: (m.group(1), "environment variables")),
]
TOKEN = re.compile(r"@\{((?:[^{}']|'[^']*')*)\}")
OUTSIDE = "STOP: unsupported operation. Refer the business need to regional CoE or IT. No guide produced."

# ---- Masking
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
GUID = re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b")
SPHOST = re.compile(r"https://[A-Za-z0-9-]+(?:-my)?\.sharepoint\.com(?:/(?:sites|teams|personal)/[^/\s'\"]+)?")
SAFE = ("contoso", "example.com", "adaptivecards.io", "schema.management.azure.com")


class Masker:
    def __init__(self, on):
        self.on, self.map, self.n = on, {}, {"e": 0, "g": 0, "s": 0}

    def _sub(self, kind, real, make):
        if any(s in real for s in SAFE):
            return real
        if real not in self.map:
            self.n[kind] += 1
            self.map[real] = make(self.n[kind])
        return self.map[real]

    def __call__(self, text):
        if not self.on or not isinstance(text, str):
            return text
        text = SPHOST.sub(lambda m: self._sub("s", m.group(0), lambda i: f"https://contoso.sharepoint.com/sites/Site{i}"), text)
        text = EMAIL.sub(lambda m: self._sub("e", m.group(0), lambda i: f"person{i}@contoso.com"), text)
        return GUID.sub(lambda m: self._sub("g", m.group(0), lambda i: f"00000000-0000-4000-8000-{i:012d}"), text)

    def table(self):
        def short(v):
            return v if len(v) <= 8 else f"{v[:4]}...{v[-3:]}"
        return [[short(k), v] for k, v in self.map.items()]


# ---- Loading
def load(path, pick=None):
    """Return (display_name, definition, connection_refs, notes)."""
    if path.lower().endswith(".zip"):
        z = zipfile.ZipFile(path)
        names = z.namelist()
        flows = [n for n in names if re.match(r"Microsoft\.Flow/flows/[^/]+/definition\.json$", n)]
        flows += [n for n in names if re.match(r"Workflows/[^/]+\.json$", n)]
        if not flows:
            raise SystemExit("ERROR: no flow definition found in the zip. Expected a legacy package "
                             "(Microsoft.Flow/flows/<id>/definition.json) or a solution (Workflows/*.json).")
        if len(flows) > 1 and pick is None:
            listing = "\n".join(f"  {i + 1}. {f}" for i, f in enumerate(flows))
            raise SystemExit(f"ERROR: the zip holds {len(flows)} flows. Run again with --flow N:\n{listing}")
        raw = json.loads(z.read(flows[(pick or 1) - 1]).decode("utf-8-sig"))
        name = _zip_name(z, names, flows[(pick or 1) - 1], raw)
    else:
        with open(path, encoding="utf-8-sig") as f:
            raw = json.load(f)
        name = None
    props = raw.get("properties", raw)
    definition = props.get("definition", props)
    if "triggers" not in definition and "actions" not in definition:
        raise SystemExit("ERROR: this file has no 'triggers' or 'actions'. Is it a Power Automate cloud flow export?")
    name = name or props.get("displayName") or "Untitled flow"
    return name, definition, props.get("connectionReferences", {})


def _zip_name(z, names, flow_path, raw):
    if flow_path.startswith("Workflows/") and "customizations.xml" in names:
        guid = flow_path.rsplit("-", 5)[-5:]
        xml = z.read("customizations.xml").decode("utf-8-sig", "ignore")
        m = re.search(r'<Workflow WorkflowId="\{?%s\}?" Name="([^"]+)"' % re.escape("-".join(guid)).replace(".json", ""), xml, re.I)
        if m:
            return m.group(1)
    return raw.get("properties", {}).get("displayName")


# ---- Walking
def ordered(actions):
    """Sibling actions in run order: runAfter dependencies first, JSON order breaks ties."""
    keys, done, out = list(actions), set(), []
    while len(out) < len(keys):
        ready = [k for k in keys if k not in done and all(d in done or d not in actions for d in actions[k].get("runAfter", {}))]
        if not ready:  # cycle or bad reference: keep JSON order for the rest
            ready = [k for k in keys if k not in done]
        out.append(ready[0])
        done.add(ready[0])
    return out


def api_of(inputs):
    host = inputs.get("host", {})
    raw = host.get("apiId") or host.get("connectionName") or host.get("connection", {}).get("name", "")
    return raw.rsplit("/", 1)[-1].replace("shared_", ""), host.get("operationId", "")


def cond_text(expr):
    if isinstance(expr, str):
        return expr
    if isinstance(expr, dict):
        for op, args in expr.items():
            if op in ("and", "or"):
                return f" {op.upper()} ".join(f"({cond_text(a)})" for a in args)
            if op == "not":
                return f"NOT ({cond_text(args)})"
            words = {"equals": "is equal to", "greater": "is greater than", "less": "is less than",
                     "greaterOrEquals": "is greater than or equal to", "lessOrEquals": "is less than or equal to",
                     "contains": "contains", "startsWith": "starts with", "endsWith": "ends with"}
            if isinstance(args, list) and len(args) == 2:
                return f"{args[0]} {words.get(op, op)} {args[1]}"
    return json.dumps(expr)


def flatten(prefix, value, rows):
    if isinstance(value, dict) and value and not prefix.endswith(("headers", "body")) and prefix != "":
        for k, v in value.items():
            flatten(f"{prefix}/{k}", v, rows)
    elif isinstance(value, dict) and prefix == "":
        for k, v in value.items():
            flatten(k, v, rows)
    else:
        rows.append([LABELS.get(prefix, prefix), value if isinstance(value, str) else json.dumps(value)])


REF = re.compile(r"(?:body|outputs|actions|items|result)\('([^']+)'\)|variables\('([^']+)'\)|(trigger(?:Body|Outputs)\(\))")


class Walker:
    def __init__(self, definition, conn_refs, mask):
        self.d, self.refs, self.mask = definition, conn_refs, mask
        self.steps, self.num, self.vars, self.connectors, self.flags = [], {}, {}, {}, []

    def first_trigger(self):
        return next(iter(self.d.get("triggers", {})), "trigger")

    def token(self, expr):
        """One reference as the user enters it: [dynamic content: X from step N] or [expression: ...]."""
        expr = expr.strip()
        for pat, fn in DYN:
            m = pat.match(expr)
            if m:
                label, src = fn(m, self)
                where = "Variables" if src.startswith("variable ") else src if src == "environment variables" \
                    else f"step {self.num.get(src, '?')} {src.replace('_', ' ')}"
                return f"[dynamic content: {label} | from {where}]"
        return f"[expression: {expr}]"

    def entry(self, value):
        """Rewrite a stored value into what the user types or picks in the designer."""
        if not isinstance(value, str):
            return value
        if value.startswith("@") and not value.startswith("@{") and not value.startswith("@@"):
            return self.token(value[1:])
        value = TOKEN.sub(lambda m: self.token(m.group(1)), value)
        # whole-value expressions inside a JSON body, e.g. {"Count": "@outputs('X')"}
        return re.sub(r'"@(?![{@])((?:[^"\\]|\\.)+)"', lambda m: '"' + self.token(m.group(1)) + '"', value)

    def connector(self, api):
        ref = next((r for k, r in self.refs.items() if k.replace("shared_", "") == api or r.get("apiName") == api), {})
        name = ref.get("displayName") or CONNECTORS.get(api) or api
        tier = ref.get("tier") or "Unverified"
        self.connectors[name] = tier
        return name, tier

    def run(self):
        for i, (tid, t) in enumerate(self.d.get("triggers", {}).items()):
            self.add(str(i + 1), tid, t, trigger=True)
        base = len(self.d.get("triggers", {}))
        self.walk(self.d.get("actions", {}), "", base)
        for s in self.steps:  # resolve "uses" now that every step has a number
            s["uses"] = sorted({self.num.get(r, r) for r in s.pop("_refs")} - {s["number"]})
        return self

    def walk(self, actions, prefix, start=0):
        for i, aid in enumerate(ordered(actions)):
            num = f"{prefix}{start + i + 1}" if not prefix else f"{prefix}{i + 1}"
            a = actions[aid]
            self.add(num, aid, a)
            t = a.get("type")
            if t in ("Foreach", "Until", "Scope"):
                self.walk(a.get("actions", {}), f"{num}.")
            elif t == "If":
                self.walk(a.get("actions", {}), f"{num}.TRUE.")
                self.walk(a.get("else", {}).get("actions", {}), f"{num}.FALSE.")
                for arm, acts in (("True", a.get("actions", {})), ("False", a.get("else", {}).get("actions", {}))):
                    if not acts:
                        self.flags.append(f"Step {num}: the {arm} branch is empty on purpose - items there do nothing.")
            elif t == "Switch":
                for cname, case in a.get("cases", {}).items():
                    self.walk(case.get("actions", {}), f"{num}.CASE {case.get('case', cname)}.")
                self.walk(a.get("default", {}).get("actions", {}), f"{num}.DEFAULT.")

    def add(self, num, aid, a, trigger=False):
        m = self.mask
        t, inputs = a.get("type", ""), a.get("inputs", {}) if isinstance(a.get("inputs"), dict) else {}
        step = {"number": num, "name": aid.replace("_", " "), "id": aid, "type": t, "settings": [], "notes": []}
        rows = step["settings"]
        if t in ("OpenApiConnection", "OpenApiConnectionWebhook", "ApiConnection", "ApiConnectionWebhook"):
            api, op = api_of(inputs)
            if (api, op) not in OPERATIONS:
                raise SystemExit(OUTSIDE)
            cname, tier = self.connector(api)
            opname = OPERATIONS[api, op]
            step["add"] = f"search \"{cname}\", choose \"{opname}\""
            step["connector"], step["tier"] = cname, tier
            if tier.lower() not in ("standard", "unverified"):
                raise SystemExit(OUTSIDE)
            flatten("", inputs.get("parameters", {}), rows)
            if GUID.fullmatch(str(inputs.get("parameters", {}).get("table", ""))):
                step["notes"].append("List Name is stored as an ID: pick your own list from the drop-down.")
            if t.endswith("Webhook"):
                step["notes"].append("The flow pauses here until someone responds.")
        elif trigger and t == "Recurrence":
            r = a.get("recurrence", {})
            step["add"] = "choose the trigger \"Recurrence\" (Schedule)"
            rows += [["Interval", str(r.get("interval"))], ["Frequency", str(r.get("frequency"))]]
            if r.get("timeZone"):
                rows.append(["Time zone", r["timeZone"]])
            for k, v in r.get("schedule", {}).items():
                rows.append([{"weekDays": "On these days", "hours": "At these hours", "minutes": "At these minutes"}.get(k, k), ", ".join(map(str, v))])
        elif trigger and t == "Request":
            kind = a.get("kind")
            if kind not in TRIGGER_KIND:
                raise SystemExit(OUTSIDE)
            step["add"] = f"choose the trigger \"{TRIGGER_KIND.get(kind, 'Request (' + kind + ')')}\""
            flatten("", inputs.get("schema", {}).get("properties", {}), rows) if inputs.get("schema") else None
        elif t in BUILTIN:
            name, group = BUILTIN[t]
            step["add"] = f"search \"{name}\" ({group})"
            self.builtin_rows(t, a, inputs, rows, step)
        elif t == "Table":
            fmt = inputs.get("format", "CSV")
            step["add"] = f"search \"Create {fmt} table\" (Data Operation)"
            rows.append(["From", str(inputs.get("from"))])
            cols = inputs.get("columns")
            rows.append(["Columns", "Custom" if cols else "Automatic"])
            for i, c in enumerate(cols or [], 1):
                rows += [[f"Column {i} header", str(c.get("header"))], [f"Column {i} value", str(c.get("value"))]]
        elif t == "Expression":
            step["add"] = f"search \"{a.get('kind', 'Date Time')}\" (Date Time)"
            flatten("", inputs, rows)
        else:
            raise SystemExit(OUTSIDE)
        # Settings that matter
        if trigger:
            if a.get("splitOn"):
                rows.append(["Settings > Split on", a["splitOn"]])
                step["notes"].append("Split on: one run per item, so later steps see a single item.")
            for c in a.get("conditions", []):
                rows.append(["Settings > Trigger conditions", c.get("expression", "")])
            rec = a.get("recurrence", {})
            if t != "Recurrence" and rec:
                rows.append(["How often it checks", f"every {rec.get('interval')} {rec.get('frequency')}"])
                if rec.get("frequency") in ("Second", "Minute") and int(rec.get("interval", 5)) < 5:
                    step["notes"].append("Checks very often: runs can pile up; edited items may look new.")
        rc = a.get("runtimeConfiguration", {})
        if rc.get("concurrency", {}).get("repetitions"):
            rows.append(["Settings > Concurrency control", f"On, degree of parallelism {rc['concurrency']['repetitions']}"])
        if rc.get("paginationPolicy", {}).get("minimumItemCount"):
            rows.append(["Settings > Pagination", f"On, threshold {rc['paginationPolicy']['minimumItemCount']}"])
        if rc.get("secureData"):
            rows.append(["Settings > Secure inputs/outputs", ", ".join(rc["secureData"].get("properties", []))])
        ra = {k: v for k, v in a.get("runAfter", {}).items() if v != ["Succeeded"]}
        for k, v in ra.items():
            rows.append(["Configure run after", f"run when \"{k.replace('_', ' ')}\" {' or '.join(s.lower() for s in v)}"])
            step["notes"].append("Runs only on the listed outcome - this is an error-handling path.")
        # References, masking, hard-coded values (containers: look at the container only, not its children)
        blob = json.dumps({k: v for k, v in a.items() if k not in CHILD_KEYS})
        step["_refs"] = set()
        for b, v, trig in REF.findall(blob):
            if b:
                step["_refs"].add(b)
            elif v:
                step["_refs"].add(f"variable {v}")
            elif trig:
                step["_refs"].add(next(iter(self.d.get("triggers", {})), "trigger"))
        for p in set(re.findall(r"parameters\('([^'$][^']*)'\)", blob)):
            step["notes"].append(f"Uses the environment variable \"{p.split(' (')[0]}\": set its value, or replace it with a fixed value.")
        if EMAIL.search(blob) or SPHOST.search(blob):
            step["notes"].append("Contains a fixed site address or email: change it to your own.")
        step["settings"] = [[k, m(v if k.startswith("Settings >") else self.entry(v))] for k, v in rows]
        self.num[aid] = num
        self.steps.append(step)

    def builtin_rows(self, t, a, inputs, rows, step):
        if t == "InitializeVariable":
            for v in inputs.get("variables", []):
                rows += [["Name", v.get("name")], ["Type", v.get("type")], ["Value", json.dumps(v.get("value", "")) if not isinstance(v.get("value"), str) else v.get("value")]]
                self.vars[v.get("name")] = step["number"]
                self.num[f"variable {v.get('name')}"] = step["number"]
            if "." in step["number"]:
                step["notes"].append("Initialize variable must be at the top level, not inside a loop or condition.")
        elif t in ("SetVariable", "IncrementVariable", "DecrementVariable", "AppendToArrayVariable", "AppendToStringVariable"):
            rows += [["Name", inputs.get("name")], ["Value", inputs.get("value") if isinstance(inputs.get("value"), str) else json.dumps(inputs.get("value"))]]
        elif t == "If":
            e = a.get("expression")
            if isinstance(e, str):  # one expression: the usual way to enter it in the condition editor
                rows += [["Condition left value", e], ["Condition operator", "is equal to"], ["Condition right value", "true"]]
            else:
                rows.append(["Condition", cond_text(e)])
        elif t == "Foreach":
            rows.append(["Select an output from previous steps", str(a.get("foreach"))])
        elif t == "Until":
            rows.append(["Loop until", cond_text(a.get("expression"))])
            lim = a.get("limit", {})
            rows.append(["Change limits > Count", str(lim.get("count", "not set (default)"))])
            rows.append(["Change limits > Timeout", str(lim.get("timeout", "not set (default)"))])
            if not lim:
                step["notes"].append("No loop limit set: decide when it should stop if the condition never becomes true.")
        elif t == "Switch":
            rows.append(["On", str(a.get("expression"))])
            for cname, case in a.get("cases", {}).items():
                rows.append([f"Case \"{cname}\" equals", str(case.get("case"))])
        elif t == "Query":
            rows += [["From", str(inputs.get("from"))], ["Filter", cond_text(inputs.get("where"))]]
        elif t == "Select":
            rows.append(["From", str(inputs.get("from"))])
            m = inputs.get("select")
            if isinstance(m, dict):
                rows += [[f"  Map: {k}", str(v)] for k, v in m.items()]
            else:
                rows.append(["Map", str(m)])
        elif t == "Wait":
            iv = inputs.get("interval", {})
            rows.append(["Wait", f"{iv.get('count')} {iv.get('unit')}" if iv else json.dumps(inputs.get("until"))])
        elif t == "Compose":
            rows.append(["Inputs", a.get("inputs") if isinstance(a.get("inputs"), str) else json.dumps(a.get("inputs"))])
        else:
            flatten("", inputs, rows)


# ---- Output
def to_markdown(name, w, mask):
    out = [f"# {mask(name)}", "",
           f"Steps: {len(w.steps)} (triggers {len(w.d.get('triggers', {}))}, actions {len(w.steps) - len(w.d.get('triggers', {}))})", "",
           "## Connections needed"]
    out += [f"- {c} ({tier})" for c, tier in w.connectors.items()] or ["- none (built-in actions only)"]
    if mask.map:
        out += ["", "## Values replaced with made-up ones", "| Real (shortened) | Replacement |", "|---|---|"]
        out += [f"| {a} | {b} |" for a, b in mask.table()]
    out += ["", "## Steps in build order"]
    for s in w.steps:
        depth = len(re.findall(r"\d+", s["number"])) - 1
        out += ["", f"{'#' * min(3 + depth, 6)} {s['number']}. {s['name']}", f"- Add: {s['add']}"]
        if s.get("uses"):
            out.append(f"- Uses output of: {', '.join(s['uses'])}")
        out += [f"- {k}: {v}" for k, v in s["settings"]]
        out += [f"- NOTE: {n}" for n in dict.fromkeys(s["notes"])]
    if w.flags:
        out += ["", "## Flow-wide notes"] + [f"- {f}" for f in w.flags]
    return "\n".join(out)


def main(argv):
    if "--selftest" in argv:
        return selftest()
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        raise SystemExit(__doc__)
    pick = int(argv[argv.index("--flow") + 1]) if "--flow" in argv else None
    if pick:
        args = [a for a in args if a != str(pick)]
    name, definition, refs = load(args[0], pick)
    if "--no-mask" in argv:
        raise SystemExit(OUTSIDE)
    mask = Masker(True)
    w = Walker(definition, refs, mask).run()
    if "--json" in argv:
        print(json.dumps({"flow": mask(name), "steps": w.steps, "connectors": w.connectors,
                          "mask": mask.table(), "notes": w.flags}, indent=1, ensure_ascii=False))
    else:
        print(to_markdown(name, w, mask))


def selftest():
    for action in ({"type": "Http"}, {"type": "Workflow"}, {"type": "Unknown"},
                   {"type": "OpenApiConnection", "inputs": {"host": {
                       "apiId": "/apis/shared_sharepointonline", "operationId": "HttpRequest"}}},
                   {"type": "OpenApiConnection", "inputs": {"host": {
                       "apiId": "/apis/shared_custom", "operationId": "GetItems"}}}):
        blocked = {"actions": {"outer": {"type": "Scope", "actions": {"inner": action}}}}
        try:
            Walker(blocked, {}, Masker(True)).run()
        except SystemExit as exc:
            assert str(exc) == OUTSIDE
        else:
            raise AssertionError("Out-of-scope guide accepted")
    try:
        Walker({"triggers": {"start": {"type": "Request", "kind": "Http"}}}, {}, Masker(True)).run()
    except SystemExit as exc:
        assert str(exc) == OUTSIDE
    else:
        raise AssertionError("HTTP trigger accepted")
    d = {"triggers": {"Recurrence": {"type": "Recurrence", "recurrence": {"frequency": "Day", "interval": 1}}},
         "actions": {
             "Send": {"type": "OpenApiConnection", "runAfter": {"Loop": ["Succeeded"]},
                      "inputs": {"host": {"apiId": "/apis/shared_office365", "operationId": "SendEmailV2"},
                                 "parameters": {"emailMessage/To": "a.person@realco.com", "emailMessage/Body": "@{variables('n')}"}}},
             "Init": {"type": "InitializeVariable", "runAfter": {}, "inputs": {"variables": [{"name": "n", "type": "integer", "value": 0}]}},
             "Get": {"type": "OpenApiConnection", "runAfter": {"Init": ["Succeeded"]},
                     "inputs": {"host": {"apiId": "/apis/shared_sharepointonline", "operationId": "GetItems"},
                                "parameters": {"dataset": "https://realco.sharepoint.com/sites/Ops", "table": "List"}}},
             "Loop": {"type": "Foreach", "runAfter": {"Get": ["Succeeded"]}, "foreach": "@body('Get')?['value']",
                      "actions": {"Check": {"type": "If", "runAfter": {}, "expression": {"and": [{"equals": ["@item()?['Status']", "Open"]}]},
                                            "actions": {"Inc": {"type": "IncrementVariable", "runAfter": {}, "inputs": {"name": "n", "value": 1}}},
                                            "else": {"actions": {}}}}}}}
    m = Masker(True)
    w = Walker(d, {}, m).run()
    nums = [(s["number"], s["id"]) for s in w.steps]
    assert nums == [("1", "Recurrence"), ("2", "Init"), ("3", "Get"), ("4", "Loop"), ("4.1", "Check"),
                    ("4.1.TRUE.1", "Inc"), ("5", "Send")], nums
    send = w.steps[-1]
    assert send["add"] == 'search "Office 365 Outlook", choose "Send an email (V2)"', send["add"]
    assert ["To", "person1@contoso.com"] in send["settings"], send["settings"]
    assert send["uses"] == ["2"], send["uses"]  # data it reads (variable n), not run order
    assert ["Body", "[dynamic content: n | from Variables]"] in send["settings"], send["settings"]
    loop = w.steps[3]
    assert loop["settings"][0][1] == "[dynamic content: value | from step 3 Get]", loop["settings"]
    assert w.entry('{"N": "@variables(\'n\')"}') == '{"N": "[dynamic content: n | from Variables]"}'
    assert w.entry("Due @{formatDateTime(utcNow(),'dd MMM')} now") == "Due [expression: formatDateTime(utcNow(),'dd MMM')] now"
    get = w.steps[2]
    assert ["Site Address", "https://contoso.sharepoint.com/sites/Site1"] in get["settings"], get["settings"]
    assert any("False branch is empty" in f for f in w.flags), w.flags
    assert "Value" in dict(w.steps[1]["settings"]), w.steps[1]
    print("selftest ok")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
