# Spec: Scan to Plan (opt-in)

**Who has this problem, and how do they handle it today?**

**Inputs** (what goes in)

**Outputs** (what comes out)

**Rules**
- Off until the gardener says yes, on a screen that says what gets sent and to whom.
- Nothing from the garden plan leaves the phone.
- The planner works the same with the camera off or the network down.
- Every pairing shown comes from Poppy's data, never from the model.

**Edge cases** (odd situations that could break it)
- No consent. No camera. No signal. Not sure. A plant Poppy doesn't know. Not a plant.

**Promises this touches (spec 11), and the test that proves each one**
| Promise | What could break it | Proof |
|---|---|---|
| P2 No account | | |
| P3 Free, never locked | Plant.id costs money per scan. Who pays? | |
| P8 Works offline | | |
| P10 Private by design | A photo leaves the phone | |

**Does this belong in Poppy?** Spec 11 says no to "AI chat or pest ID". Why is this different?

**Done when**
- [ ]
