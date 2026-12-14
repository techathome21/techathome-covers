# LAB acceptance — V1.0.0

Date: 2026-12-14. Maintainer approved stable publication and accepted all 16 cases; future defects will be addressed in patch releases. Acceptance is not evidence that every test was executed.

| Case | Evidence / disposition |
|---|---|
| CV01–CV07 | Observed installation, label discovery, global/area/floor metrics, 49 entities, unknown position excluded |
| CV08 | Accepted; complete close/open cycle not separately documented |
| CV09 | Closing observed; opening accepted without separate observation |
| CV10 | Position changed 60→80, global/floor average 50→60; attribute-only event not independently isolated |
| CV11 | Observed replacement of labelled kitchen cover by office cover; 58 entities, empty kitchen/piso 1 retained |
| CV12 | Accepted without separate native area/floor transfer test |
| CV13 | Empty scope preservation observed; deletion/recreation accepted without separate test |
| CV14 | Accepted without separate virtual-device lifecycle test |
| CV15 | Accepted without separate restart test |
| CV16 | Accepted without separate coexistence test |

Observed final stationary snapshot: two open covers at 40% and 80%, 60% average, 100% availability, 58 entities. During closing, one open and one closing, with no double counting. No customer entity identifiers are included here.

Model unit tests cover empty, state partition, missing/invalid position, closed, unavailable, motion and position change. HACS installation and full HA automated integration tests are not independently verified.
