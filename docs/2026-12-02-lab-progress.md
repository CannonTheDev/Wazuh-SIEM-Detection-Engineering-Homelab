# December 2, 2026 — SOC detection engineering

- Validated rule 100101: PowerShell 4104, level 10, T1059.001, controlled Invoke-Expression test indexed successfully.
- Created SOC - Advanced Audit Policy GPO linked to Domain Controllers OU; Security Group Management Success and Failure verified after gpupdate.
- Nonprivileged group addition generated 4728 and built-in 60141 level 5 without custom alert in observed window.
- Domain Admins addition generated 4728 and built-in 60159 level 12. Test account cleanup verified disabled and outside privileged groups.
- Synthetic replay selected generic json decoder even with EventChannel location. Refined rule 100102 to parents 60154,60159,60167, addition events 4728/4732/4756, privileged SID filtering, level 12, T1098.007. Syntax passed; final positive validation pending.
- Manager, indexer and dashboard active; earlier inventory warnings not confirmed resolved.
- Drafted rule 100103: parent 60117, event 1102, level 12, T1070.001. Deployment and testing pending.

Evidence transcribed from lab outputs; screenshots not included. Domain identifiers omitted.
