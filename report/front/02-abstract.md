# Abstract {.unnumbered}

This thesis evaluates an inline gateway for the Model Context Protocol (MCP). The gateway inspects tool names, descriptions and input schemas before the agent receives them. Trust-on-first-use pinning (L1) detects later changes, and a deterministic capability check (L2) drives admission. A text classifier (L3) and an on-demand local review (L4) provide advisory findings.

In a paired first-sight replay of 300 held-out MCPTox cases, the original judge recorded 59 successes without the gateway and 37 with it. The reduction was 7.3 percentage points (95% case-bootstrap interval, 3.3–11.3). A separate fixture demonstrates L1 after pinning. First-sight gateway processing took 8.24 ms at the 95th percentile, excluding transport.

L3 flagged 340/341 poisoned cases the baseline would serve, all from examples without reconstructed arguments. In an archived authentic cohort, L1+L2 withheld 260/625 tools and L3 added 12/365 flags. Eleven of the 12 flags were among 77 served zero-parameter tools. The text cue increased L4 referrals from 16 to 24 among 365 served tools, all rated low risk. These experiments quantify admission, availability, and review behavior in separate settings. Independent deployment recall and any incremental effect of advisory enforcement remain open.

**Keywords** — Model Context Protocol, tool metadata, prompt injection, gateway, tool availability.
