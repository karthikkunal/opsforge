package opsforge.deploy
default allow := false
allow if { input.signature.valid; input.scan.critical == 0; input.environment != "production" }
allow if { input.signature.valid; input.scan.critical == 0; input.environment == "production"; input.approval.approved }
deny contains "unsigned recipe" if { not input.signature.valid }
deny contains "critical vulnerabilities found" if { input.scan.critical > 0 }
