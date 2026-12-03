# Advanced audit policy and validation
Create a dedicated GPO linked to Domain Controllers OU. Computer Configuration > Policies > Windows Settings > Security Settings > Advanced Audit Policy Configuration > Audit Policies > Account Management > Audit Security Group Management: enable Success and Failure. Apply gpupdate /force and verify with auditpol /get /subcategory:"Security Group Management". Local auditpol settings had reverted before the GPO fix.

| Test | Observed result |
|---|---|
| Repeated failed logons within 60 seconds | 100100 level 10 |
| One or three failures; five spread over 90 seconds | Built-in 60122 only in observed test windows |
| Controlled Invoke-Expression test | 4104 and 100101 level 10, indexed |
| Ordinary group addition | 4728 and 60141 level 5, no initial 100102 |
| Domain Admins addition before refinement | 4728 and 60159 level 12 |
| Final 100102 configuration | Syntax passed, manager active; positive and regression tests pending |
| Synthetic replay | Generic json decoder, even with -l EventChannel; native Windows hierarchy not exercised |
| 100103 | Draft only |

Test account cleanup verified disabled and no privileged group memberships listed. All three central services active; earlier inventory indexer warnings not confirmed resolved. Results transcribed from lab observations, not original screenshots. No real incident dataset validation yet. Do not clear existing logs; preserve evidence.
