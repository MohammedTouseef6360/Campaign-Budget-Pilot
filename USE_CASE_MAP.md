# Use Case Map

This file is the maintained index of every backend use case in Campaign Budget Pilot. It records the worked examples, the full scored case coverage, and the connection between each use case and the backend features.

## How to read this file

- **Worked cases** are the 37 sample requests with expected plans in `dataset/sample_output.csv`.
- **Scored cases** are the 500 requests in `dataset/marketing_requests.csv`.
- **Router labels** are assigned by `code/case_router.py`.
- **Connections** show which backend feature handles each part of the case.

## Use case families and backend connections

- **Standard allocation**
  - Trigger: normal budget request with no special A/B, pending, language, or creative trap.
  - Evidence: eligible scopes, settled outcomes, secondary reports, ad limits.
  - Decision: rank by the client objective and fund full caps in order.
  - Connected files: `case_router.py`, `decision_engine.py`, `evaluator.py`.

- **Cost per outcome**
  - Trigger: `objective=cost_per_outcome`.
  - Evidence: spend and qualifying outcomes for each ad/scope option.
  - Decision: lower cost per settled outcome wins.
  - Connected files: `decision_engine.py` option ranking and decision metrics.

- **Net value**
  - Trigger: `objective=net_value`.
  - Evidence: value per observed dollar, including signed per-ad contribution terms in the question.
  - Decision: highest value per dollar wins.
  - Connected files: `case_router.py`, `decision_engine.py` contribution parser and ranking.

- **Block outcomes**
  - Trigger: `objective=max_confirmed_outcomes`.
  - Evidence: settled qualifying counts and block constraints.
  - Decision: rank by confirmed outcome count and respect block caps.
  - Connected files: `case_router.py`, `decision_engine.py`.

- **A/B comparison**
  - Trigger: question mentions a completed comparison, comparison extract, delivery IDs, or A/B test.
  - Evidence: `ab_tests.sqlite`, arm definitions, outcomes, and secondary metrics.
  - Decision: use completed results when available by cutoff; otherwise propose a test.
  - Connected files: `case_router.py`, `decision_engine.py` comparison builder.

- **Pending evidence**
  - Trigger: question mentions pending, arriving, due, late, or results that cannot change today.
  - Evidence: only records visible by `as_of` can support the plan.
  - Decision: do not let late reports change current spend; explain the limitation.
  - Connected files: `case_router.py`, `decision_engine.py` cutoff checks, rationale builder.

- **Eligibility trap**
  - Trigger: question mentions language, eligibility, out-of-scope, ineligible, signed terms, storefront, clearance, or named market.
  - Evidence: `case_scopes.sqlite`, ad copy, audience language, placement, and ad limits.
  - Decision: reject ineligible options even if they look cheaper.
  - Connected files: `case_router.py`, `decision_engine.py` eligibility engine, evaluator.

- **Creative / test only**
  - Trigger: question asks for creative edit, new brief, opening, timestamp, image detail, copy line, or follow-up test.
  - Evidence: ad copy, CTA, image details, video segments, and completed comparisons.
  - Decision: produce keep/edit/make guidance; no forced spend when budget is zero.
  - Connected files: `case_router.py`, `decision_engine.py` creative builder.

## Worked sample cases

| case | campaign | objective | secondary | limit | budget | as_of | router | expected allocation | unalloc | comparisons | creatives |
|---|---|---|---|---|---:|---|---|---:|---:|---:|---:|
| case_01 | campaign_03 | cost_per_outcome | seven_day_uninstall_rate | <= 10.0% | 180.0 | 2026-06-05 | ab_test | ad_12@scope_110=55; ad_13@scope_29=110 | 15 | 2 | 1 |
| case_02 | campaign_01 | cost_per_outcome | kit_request_rejection_rate | <= 8% | 171.0 | 2026-01-17 | eligibility_trap | ad_05@scope_54=77; ad_04@scope_40=77 | 17 | 0 | 0 |
| case_03 | campaign_02 | max_confirmed_outcomes | late_gift_fulfillment_rate | <= 6% | 185.0 | 2026-12-11 | block_outcomes | ad_06@scope_76=73 | 112 | 0 | 0 |
| case_04 | campaign_03 | cost_per_outcome | seven_day_uninstall_rate | <= 14% | 165.0 | 2026-05-26 | pending_evidence | ad_16@scope_69=81 | 84 | 0 | 0 |
| case_05 | campaign_04 | cost_per_outcome | gift_claim_rejection_rate | <= 11% | 182.0 | 2026-12-07 | eligibility_trap | ad_21@scope_117=87; ad_23@scope_88=74 | 21 | 0 | 0 |
| case_06 | campaign_05 | cost_per_outcome | guide_delivery_failure_rate | <= 7% | 160.0 | 2026-02-04 | eligibility_trap | ad_27@scope_02=74; ad_27@scope_104=86 | 0 | 0 | 0 |
| case_07 | campaign_06 | cost_per_outcome | port_completion_failure_rate | <= 14% | 200.0 | 2026-03-10 | eligibility_trap | ad_31@scope_92=65; ad_28@scope_48=78 | 57 | 0 | 0 |
| case_08 | campaign_07 | cost_per_outcome | compatible_case_return_rate | <= 9% | 131.0 | 2026-05-07 | eligibility_trap | ad_36@scope_119=82 | 49 | 0 | 0 |
| case_09 | campaign_08 | cost_per_outcome | trade_in_estimate_disqualification_rate | <= 12% | 200.0 | 2026-11-07 | eligibility_trap | ad_38@scope_118=98; ad_40@scope_90=66 | 36 | 0 | 0 |
| case_10 | campaign_09 | cost_per_outcome | fold8_switcher_return_rate | <= 8% | 177.0 | 2026-03-21 | eligibility_trap | ad_41@scope_42=103; ad_41@scope_36=74 | 0 | 0 | 0 |
| case_11 | campaign_10 | cost_per_outcome | ai_factory_guide_delivery_success_rate | >= 92% | 200.0 | 2026-08-07 | eligibility_trap | ad_47@scope_17=78; ad_48@scope_96=66 | 56 | 0 | 0 |
| case_12 | campaign_11 | net_value | playset_return_rate | <= 13% | 125.0 | 2026-12-16 | net_value | ad_53@scope_101=75; ad_53@scope_46=50 | 0 | 0 | 0 |
| case_13 | campaign_12 | cost_per_outcome | qualified_demo_no_show_rate | <= 15% | 200.0 | 2026-01-19 | pending_evidence |  | 200 | 0 | 0 |
| case_14 | campaign_13 | cost_per_outcome | two_channel_publish_success_rate | >= 89% | 160.0 | 2026-04-01 | eligibility_trap | ad_59@scope_57=69; ad_60@scope_14=88 | 3 | 0 | 0 |
| case_15 | campaign_14 | cost_per_outcome | first_session_eligibility_rejection_rate | <= 5% | 171.0 | 2026-09-20 | eligibility_trap | ad_63@scope_99=70 | 101 | 0 | 0 |
| case_16 | campaign_15 | cost_per_outcome | multipack_stock_cancellation_rate | <= 10% | 200.0 | 2026-12-17 | eligibility_trap | ad_69@scope_93=30; ad_70@scope_121=89; ad_70@scope_93=45 | 36 | 0 | 0 |
| case_17 | campaign_16 | cost_per_outcome | parlour_code_rejection_rate | <= 12% | 128.0 | 2026-05-10 | eligibility_trap | ad_73@scope_114=69; ad_71@scope_63=59 | 0 | 0 | 0 |
| case_18 | campaign_17 | cost_per_outcome | dealer_no_show_rate | <= 18% | 200.0 | 2026-04-13 | eligibility_trap | ad_76@scope_12=78; ad_75@scope_122=68 | 54 | 0 | 0 |
| case_19 | campaign_18 | cost_per_outcome | substitution_rate | <= 7% | 182.0 | 2026-07-07 | pending_evidence | ad_82@scope_74=81 | 101 | 0 | 0 |
| case_20 | campaign_19 | cost_per_outcome | first_delivery_failure_rate | <= 11% | 191.0 | 2026-11-27 | eligibility_trap | ad_87@scope_34=94; ad_87@scope_09=74 | 23 | 0 | 0 |
| case_21 | campaign_20 | cost_per_outcome | air_monarch_return_rate | <= 10% | 154.0 | 2026-09-30 | standard_allocation | ad_92@scope_68=99; ad_94@scope_08=55 | 0 | 0 | 0 |
| case_22 | campaign_21 | cost_per_outcome | seven_day_uninstall_rate | <= 8% | 200.0 | 2026-10-16 | standard_allocation | ad_99@scope_23=78; ad_100@scope_109=78 | 44 | 0 | 0 |
| case_23 | campaign_22 | cost_per_outcome | paid_pickup_cancellation_rate | <= 9% | 137.0 | 2026-07-19 | ab_test | ad_103@scope_59=77 | 60 | 0 | 0 |
| case_24 | campaign_23 | cost_per_outcome | test_checkout_misrouting_rate | <= 4% | 177.0 | 2026-10-08 | eligibility_trap | ad_107@scope_38=84; ad_108@scope_66=93 | 0 | 0 | 0 |
| case_25 | campaign_24 | cost_per_outcome | published_workflow_verification_rate | >= 94% | 171.0 | 2026-02-15 | standard_allocation | ad_113@scope_94=65 | 106 | 0 | 0 |
| case_26 | campaign_25 | cost_per_outcome | soundgear_clips_return_rate | <= 12% | 162.0 | 2026-07-23 | pending_evidence | ad_120@scope_70=25; ad_120@scope_113=87; ad_117@scope_70=50 | 0 | 0 | 0 |
| case_27 | campaign_26 | net_value | coastal_collection_return_rate | <= 7% | 197.0 | 2026-06-27 | net_value | ad_124@scope_26=84; ad_123@scope_07=86 | 27 | 0 | 0 |
| case_28 | campaign_27 | cost_per_outcome | featured_bar_substitution_rate | <= 9% | 177.0 | 2026-05-18 | eligibility_trap | ad_127@scope_81=76; ad_128@scope_22=78 | 23 | 0 | 0 |
| case_29 | campaign_28 | cost_per_outcome | sandbox_publish_verification_rate | >= 90% | 145.0 | 2026-09-08 | eligibility_trap | ad_132@scope_55=96 | 49 | 0 | 0 |
| case_30 | campaign_29 | cost_per_outcome | starter_review_test_failure_rate | <= 16% | 188.0 | 2026-10-21 | eligibility_trap | ad_135@scope_71=71; ad_137@scope_27=81 | 36 | 1 | 1 |
| case_31 | campaign_30 | cost_per_outcome | workflow_verification_failure_rate | <= 6% | 151.0 | 2026-11-26 | ab_test | ad_139@scope_82=79; ad_139@scope_61=72 | 0 | 0 | 0 |
| case_32 | campaign_22 | cost_per_outcome | paid_pickup_cancellation_rate | <= 8% | 40 | 2026-07-12 | ab_test | ad_102@scope_123=40 | 0 | 2 | 1 |
| case_33 | campaign_19 | cost_per_outcome | first_order_delivery_failure_rate | <= 10% | 50 | 2026-11-18 | eligibility_trap | ad_85@scope_124=50 | 0 | 1 | 1 |
| case_34 | campaign_03 | cost_per_outcome | seven_day_uninstall_rate | <= 10% | 0 | 2026-06-15 | ab_test |  | 0 | 1 | 1 |
| case_35 | campaign_17 | cost_per_outcome | dealer_no_show_rate | <= 18% | 70 | 2026-04-15 | eligibility_trap | ad_76@scope_126=50 | 20 | 0 | 0 |
| case_636 | campaign_30 | cost_per_outcome | workflow_verification_failure_rate | <= 6% | 150 | 2026-11-22 | eligibility_trap | ad_139@scope_327=90 | 60 | 1 | 1 |
| case_637 | campaign_30 | cost_per_outcome | workflow_verification_failure_rate | <= 6% | 150 | 2026-11-22 | ab_test | ad_139@scope_328=120 | 30 | 1 | 1 |

The backend currently matches all 37 worked allocations exactly. Verify with:

```bash
py code/selftest.py
```

## Full scored set summary

- Total scored requests: 500

### Objectives

- cost_per_outcome: 418
- net_value: 52
- max_confirmed_outcomes: 30

### Secondary metrics

- seven_day_uninstall_rate: 32
- failed_guide_delivery_rate: 30
- late_gift_fulfillment_rate: 20
- late_gift_delivery_rate: 20
- coastal_collection_return_rate: 20
- stock_related_cancellation_rate: 18
- invalid_campaign_code_rate: 18
- first_order_delivery_failure_rate: 18
- eligible_fold8_return_rate: 16
- two_channel_publication_failure_rate: 16
- kit_eligibility_rejection_rate: 16
- number_transfer_failure_rate: 16
- first_sandbox_publish_failure_rate: 16
- paid_pickup_cancellation_rate: 16
- install_eligibility_rejection_rate: 16
- first_exercise_test_failure_rate: 16
- eligible_air_monarch_iv_return_rate: 16
- eligible_soundgear_clips_return_rate: 16
- featured_bar_substitution_rate: 16
- live_mode_misrouting_rate: 16
- dealer_no_show_rate: 16
- eligible_case_return_rate: 16
- invalid_estimate_rate: 16
- substitution_rate: 16
- post_publish_verification_failure_rate: 16
- rejected_eligible_area_claim_rate: 14
- qualified_demo_no_show_rate: 14
- workflow_verification_failure_rate: 14
- approved_poster_share_of_qr_entries: 2
- correct_practice_org_share_of_workflow_starts: 2

### Campaign coverage

- campaign_02: 20
- campaign_11: 20
- campaign_26: 20
- campaign_15: 18
- campaign_16: 18
- campaign_19: 18
- campaign_23: 18
- campaign_21: 16
- campaign_04: 16
- campaign_09: 16
- campaign_13: 16
- campaign_12: 16
- campaign_01: 16
- campaign_10: 16
- campaign_06: 16
- campaign_28: 16
- campaign_22: 16
- campaign_14: 16
- campaign_29: 16
- campaign_20: 16
- campaign_25: 16
- campaign_27: 16
- campaign_17: 16
- campaign_03: 16
- campaign_07: 16
- campaign_08: 16
- campaign_30: 16
- campaign_18: 16
- campaign_24: 16
- campaign_05: 16

### Router label totals

- eligibility_trap: 194
- ab_test: 149
- standard_allocation: 63
- net_value: 52
- block_outcomes: 30
- creative_test_only: 9
- pending_evidence: 3

### All scored cases by router label

- ab_test: case_46, case_52, case_57, case_58, case_68, case_71, case_72, case_73, case_78, case_82, case_85, case_86, case_89, case_91, case_93, case_99, case_100, case_106, case_113, case_121, case_122, case_126, case_127, case_133, case_140, case_142, case_143, case_152, case_153, case_160, case_161, case_165, case_170, case_176, case_182, case_190, case_192, case_193, case_195, case_196, case_198, case_200, case_205, case_207, case_216, case_217, case_221, case_224, case_228, case_229, case_233, case_240, case_241, case_246, case_249, case_251, case_264, case_268, case_274, case_277, case_283, case_287, case_288, case_300, case_302, case_305, case_306, case_313, case_314, case_319, case_320, case_325, case_328, case_331, case_332, case_333, case_336, case_350, case_352, case_354, case_359, case_371, case_374, case_375, case_376, case_377, case_379, case_383, case_384, case_386, case_388, case_391, case_392, case_394, case_397, case_401, case_402, case_404, case_409, case_413, case_414, case_415, case_416, case_425, case_433, case_435, case_437, case_446, case_448, case_449, case_454, case_455, case_456, case_457, case_465, case_469, case_471, case_479, case_483, case_485, case_490, case_495, case_500, case_502, case_515, case_517, case_523, case_528, case_533, case_534, case_536, case_561, case_565, case_573, case_579, case_582, case_587, case_588, case_592, case_598, case_600, case_601, case_607, case_612, case_618, case_625, case_627, case_628, case_631
- block_outcomes: case_54, case_63, case_90, case_115, case_128, case_131, case_132, case_156, case_179, case_197, case_202, case_247, case_272, case_293, case_307, case_308, case_440, case_442, case_462, case_464, case_466, case_477, case_494, case_512, case_516, case_520, case_550, case_568, case_586, case_597
- creative_test_only: case_48, case_123, case_166, case_219, case_236, case_250, case_378, case_412, case_613
- eligibility_trap: case_41, case_43, case_47, case_49, case_50, case_55, case_60, case_61, case_62, case_64, case_65, case_70, case_75, case_76, case_77, case_80, case_83, case_88, case_94, case_103, case_107, case_109, case_111, case_112, case_114, case_116, case_117, case_118, case_129, case_134, case_135, case_138, case_139, case_148, case_149, case_162, case_164, case_168, case_169, case_172, case_175, case_178, case_184, case_188, case_201, case_208, case_209, case_210, case_213, case_214, case_215, case_218, case_225, case_226, case_231, case_237, case_244, case_255, case_256, case_257, case_258, case_260, case_261, case_263, case_265, case_267, case_275, case_276, case_281, case_289, case_294, case_295, case_298, case_299, case_303, case_309, case_311, case_316, case_317, case_318, case_323, case_326, case_327, case_329, case_330, case_334, case_335, case_337, case_347, case_348, case_351, case_353, case_355, case_358, case_361, case_362, case_366, case_370, case_380, case_382, case_387, case_389, case_393, case_395, case_396, case_398, case_400, case_411, case_417, case_418, case_419, case_421, case_422, case_423, case_424, case_426, case_427, case_429, case_431, case_432, case_434, case_438, case_441, case_443, case_444, case_447, case_452, case_459, case_463, case_473, case_480, case_481, case_484, case_486, case_487, case_488, case_491, case_499, case_501, case_503, case_507, case_510, case_514, case_519, case_521, case_522, case_525, case_529, case_531, case_535, case_538, case_539, case_541, case_542, case_543, case_546, case_551, case_552, case_553, case_555, case_556, case_567, case_570, case_571, case_572, case_574, case_575, case_576, case_578, case_580, case_584, case_590, case_593, case_595, case_596, case_599, case_602, case_604, case_608, case_609, case_611, case_614, case_617, case_619, case_620, case_621, case_629, case_632, case_634, case_635, case_638, case_639, case_640, case_641
- net_value: case_36, case_44, case_59, case_67, case_81, case_145, case_150, case_151, case_155, case_158, case_177, case_180, case_183, case_199, case_211, case_212, case_222, case_227, case_243, case_245, case_273, case_282, case_285, case_291, case_296, case_304, case_339, case_343, case_346, case_364, case_399, case_407, case_451, case_458, case_460, case_468, case_470, case_472, case_474, case_492, case_518, case_532, case_547, case_557, case_559, case_569, case_577, case_589, case_591, case_606, case_610, case_626
- pending_evidence: case_189, case_642, case_643
- standard_allocation: case_37, case_38, case_74, case_87, case_101, case_102, case_119, case_124, case_141, case_147, case_157, case_171, case_173, case_191, case_232, case_234, case_235, case_238, case_242, case_253, case_254, case_266, case_270, case_290, case_297, case_312, case_315, case_322, case_340, case_342, case_349, case_360, case_365, case_367, case_372, case_385, case_390, case_406, case_408, case_430, case_436, case_450, case_453, case_461, case_467, case_482, case_497, case_498, case_505, case_513, case_526, case_537, case_544, case_545, case_548, case_554, case_562, case_581, case_585, case_603, case_605, case_622, case_624

## Maintenance rules

- If a new case type appears, update `code/case_router.py`, then add the rule to this file.
- If a case family needs new decision logic, update `code/decision_engine.py` and verify it with `py code/selftest.py`.
- If a new validation check is needed, update `code/evaluator.py` and rerun `py code/main.py --evaluate`.
- If the dataset changes, regenerate this index from the sample and full request CSVs.
- Keep this file aligned with `BACKEND_FEATURE_MAP.md` and `HACKATHON_NOTES.md`.
