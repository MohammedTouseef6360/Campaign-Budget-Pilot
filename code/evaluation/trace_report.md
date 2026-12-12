# Scored Agent Traces

Cases: 500

## case_36

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":125.0,"scope":{"scope_id":"scope_1379"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":6160.0},"qualifying_outcomes":280,"scope":{"scope_id":"scope_1379"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.6145},"spend_usd":1340.64},{"ad_variant_id":"ad_11","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":5600.0},"qualifying_outcomes":224,"scope":{"scope_id":"scope_1379"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.8462},"spend_usd":1340.64}]`
- Evidence source IDs: `["case_36","outcome-report_4980","scope_1379","secondary-report_2383"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_09 at scope_1379 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_37

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_98","allocation_usd":65.0,"scope":{"scope_id":"scope_655"}},{"ad_variant_id":"ad_98","allocation_usd":35.0,"scope":{"scope_id":"scope_656"}}]`
- Unallocated: $30.00
- Top decision metrics: `[{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.7857},"qualifying_outcomes":154,"scope":{"scope_id":"scope_655"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9137},"spend_usd":1045.0},{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.875},"qualifying_outcomes":88,"scope":{"scope_id":"scope_655"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":1045.0},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":20.188},"qualifying_outcomes":55,"scope":{"scope_id":"scope_656"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":1110.34}]`
- Evidence source IDs: `["ad-limit_131","case_37","outcome-report_2768","outcome-report_2772","scope_655","scope_656","secondary-report_1383","secondary-report_1385"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_98 at scope_655 for $65.0, Fund ad_98 at scope_656 for $35.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $30.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_38

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_67","allocation_usd":145.0,"scope":{"scope_id":"scope_329"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.6233},"qualifying_outcomes":384,"scope":{"scope_id":"scope_329"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":1007.36},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.3137},"qualifying_outcomes":304,"scope":{"scope_id":"scope_329"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":1007.36}]`
- Evidence source IDs: `["case_38","outcome-report_1628","scope_329","secondary-report_883"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_67 at scope_329 for $145.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_41

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_147","allocation_usd":135.0,"scope":{"scope_id":"scope_140"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_147","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.802},"qualifying_outcomes":175,"scope":{"scope_id":"scope_140"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.8627},"spend_usd":665.35},{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.6409},"qualifying_outcomes":77,"scope":{"scope_id":"scope_140"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2727},"spend_usd":665.35}]`
- Evidence source IDs: `["case_41","outcome-report_1144","scope_140","secondary-report_634"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $135. Fund ad_147 at scope_140 for $135.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_43

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_42","allocation_usd":80.0,"scope":{"scope_id":"scope_333"}}]`
- Unallocated: $80.00
- Top decision metrics: `[{"ad_variant_id":"ad_41","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.149},"qualifying_outcomes":20,"scope":{"scope_id":"scope_333"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":82.98},{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.5436},"qualifying_outcomes":11,"scope":{"scope_id":"scope_333"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":82.98}]`
- Evidence source IDs: `["ad-limit_71","case_43","outcome-report_1641","scope_333","secondary-report_890"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_42 at scope_333 for $80.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $80.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_44

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":125.0,"scope":{"scope_id":"scope_1380"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4400.0},"qualifying_outcomes":200,"scope":{"scope_id":"scope_1380"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.2857},"spend_usd":775.1},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4000.0},"qualifying_outcomes":160,"scope":{"scope_id":"scope_1380"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.8387},"spend_usd":775.1}]`
- Evidence source IDs: `["case_44","outcome-report_4984","scope_1380","secondary-report_2385"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_50 at scope_1380 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_46

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_58","allocation_usd":135.0,"scope":{"scope_id":"scope_1082"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1353},"qualifying_outcomes":75,"scope":{"scope_id":"scope_1082"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.4167},"spend_usd":310.15},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6391},"qualifying_outcomes":55,"scope":{"scope_id":"scope_1082"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8039},"spend_usd":310.15}]`
- Evidence source IDs: `["case_46","outcome-report_4120","scope_1082","secondary-report_2029"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_58 at scope_1082 for $135.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_47

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_162","allocation_usd":135.0,"scope":{"scope_id":"scope_177"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_162","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3569},"qualifying_outcomes":104,"scope":{"scope_id":"scope_177"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.7527},"spend_usd":453.12},{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.44},"qualifying_outcomes":48,"scope":{"scope_id":"scope_177"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":11.236},"spend_usd":453.12}]`
- Evidence source IDs: `["case_47","outcome-report_1256","scope_177","secondary-report_692"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $135. Fund ad_162 at scope_177 for $135.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_48

- Router: `creative_test_only` — Question asks for creative analysis or a future test rather than standard spend only.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_160","allocation_usd":130.0,"scope":{"scope_id":"scope_173"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_160","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.4236},"qualifying_outcomes":100,"scope":{"scope_id":"scope_173"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":19.2},"spend_usd":342.36},{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.7809},"qualifying_outcomes":44,"scope":{"scope_id":"scope_173"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":18.75},"spend_usd":342.36}]`
- Evidence source IDs: `["case_48","outcome-report_1244","scope_173","secondary-report_686"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $130. Fund ad_160 at scope_173 for $130.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for creative analysis or a future test rather than standard spend only.

## case_49

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_72","allocation_usd":150.0,"scope":{"scope_id":"scope_666"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.9825},"qualifying_outcomes":64,"scope":{"scope_id":"scope_666"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5949},"spend_usd":382.88},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.7018},"qualifying_outcomes":44,"scope":{"scope_id":"scope_668"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.7568},"spend_usd":382.88}]`
- Evidence source IDs: `["case_49","outcome-report_2811","scope_666","scope_668","secondary-report_1404"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_72 at scope_666 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_50

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $166.00
- Allocations: `[{"ad_variant_id":"ad_01","allocation_usd":47.0,"scope":{"scope_id":"scope_287"}},{"ad_variant_id":"ad_05","allocation_usd":68.0,"scope":{"scope_id":"scope_288"}}]`
- Unallocated: $51.00
- Top decision metrics: `[{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3333},"qualifying_outcomes":21,"scope":{"scope_id":"scope_287"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":91.0},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0667},"qualifying_outcomes":15,"scope":{"scope_id":"scope_288"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8889},"spend_usd":91.0},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.25},"qualifying_outcomes":28,"scope":{"scope_id":"scope_287"},"secondary":{"limit":12.0,"meets_limit":false,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.2857},"spend_usd":91.0}]`
- Evidence source IDs: `["ad-limit_09","ad-limit_10","case_50","outcome-report_1499","outcome-report_1501","scope_287","scope_288","secondary-report_819","secondary-report_820"]`
- Comparison statuses: `[]`
- Rationale: Budget $166. Fund ad_01 at scope_287 for $47.0, Fund ad_05 at scope_288 for $68.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $51.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_52

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_71","allocation_usd":150.0,"scope":{"scope_id":"scope_191"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.3381},"qualifying_outcomes":48,"scope":{"scope_id":"scope_191"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.1743},"spend_usd":352.23},{"ad_variant_id":"ad_167","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.805},"qualifying_outcomes":24,"scope":{"scope_id":"scope_191"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":211.32}]`
- Evidence source IDs: `["ad-limit_703","case_52","outcome-report_1298","scope_191","secondary-report_714"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $150. Fund ad_71 at scope_191 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_54

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_41","allocation_usd":150.0,"scope":{"scope_id":"scope_336"}}]`
- Unallocated: $10.00
- Top decision metrics: `[{"ad_variant_id":"ad_41","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":336.0},"qualifying_outcomes":336,"scope":{"scope_id":"scope_336"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6271},"spend_usd":1453.08},{"ad_variant_id":"ad_42","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":156.0},"qualifying_outcomes":156,"scope":{"scope_id":"scope_336"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":1453.08}]`
- Evidence source IDs: `["ad-limit_713","ad-limit_714","case_54","outcome-report_1651","outcome-report_1654","scope_336","secondary-report_894"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_41 at scope_336 for $150.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $10.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_55

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_47","allocation_usd":60.0,"scope":{"scope_id":"scope_338"}}]`
- Unallocated: $60.00
- Top decision metrics: `[{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2825},"qualifying_outcomes":60,"scope":{"scope_id":"scope_338"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3097},"spend_usd":316.95},{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_338"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5172},"spend_usd":266.9}]`
- Evidence source IDs: `["ad-limit_72","case_55","outcome-report_1659","scope_338","secondary-report_898"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $120. Fund ad_47 at scope_338 for $60.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $60.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_57

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_28","allocation_usd":145.0,"scope":{"scope_id":"scope_1085"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0986},"qualifying_outcomes":84,"scope":{"scope_id":"scope_1085"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":428.28},{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.2982},"qualifying_outcomes":68,"scope":{"scope_id":"scope_1085"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":428.28}]`
- Evidence source IDs: `["case_57","outcome-report_4128","scope_1085","secondary-report_2032"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_28 at scope_1085 for $145.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_58

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_131","allocation_usd":120.0,"scope":{"scope_id":"scope_241"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.1982},"qualifying_outcomes":55,"scope":{"scope_id":"scope_241"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8889},"spend_usd":615.9},{"ad_variant_id":"ad_184","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_241"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8765},"spend_usd":615.9}]`
- Evidence source IDs: `["case_58","outcome-report_1450","scope_241","secondary-report_795"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $120. Fund ad_131 at scope_241 for $120.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_59

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_102","allocation_usd":135.0,"scope":{"scope_id":"scope_340"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_102","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":220,"scope":{"scope_id":"scope_340"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":1024.2},{"ad_variant_id":"ad_101","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":160,"scope":{"scope_id":"scope_340"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.1856},"spend_usd":1024.2}]`
- Evidence source IDs: `["ad-limit_739","case_59","outcome-report_1666","scope_340","secondary-report_900"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_102 at scope_340 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_60

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_71","allocation_usd":150.0,"scope":{"scope_id":"scope_343"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.337},"qualifying_outcomes":40,"scope":{"scope_id":"scope_343"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":373.48},{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.2247},"qualifying_outcomes":60,"scope":{"scope_id":"scope_342"},"secondary":{"limit":10.0,"meets_limit":false,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":11.0},"spend_usd":373.48}]`
- Evidence source IDs: `["case_60","outcome-report_1675","scope_342","scope_343","secondary-report_904"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_71 at scope_343 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_61

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_63","allocation_usd":140.0,"scope":{"scope_id":"scope_1087"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.1431},"qualifying_outcomes":78,"scope":{"scope_id":"scope_1087"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":1.6667},"spend_usd":635.16},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.1431},"qualifying_outcomes":78,"scope":{"scope_id":"scope_1087"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.2727},"spend_usd":635.16}]`
- Evidence source IDs: `["case_61","outcome-report_4136","scope_1087","secondary-report_2035"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_63 at scope_1087 for $140.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_62

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_136","allocation_usd":62.0,"scope":{"scope_id":"scope_675"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5944},"qualifying_outcomes":80,"scope":{"scope_id":"scope_675"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.3448},"spend_usd":447.55}]`
- Evidence source IDs: `["ad-limit_140","case_62","outcome-report_2835","scope_674","scope_675","secondary-report_1415"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_136 at scope_675 for $62.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_63

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_28","allocation_usd":131.0,"scope":{"scope_id":"scope_345"}}]`
- Unallocated: $14.00
- Top decision metrics: `[{"ad_variant_id":"ad_28","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":136.0},"qualifying_outcomes":136,"scope":{"scope_id":"scope_345"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":414.16},{"ad_variant_id":"ad_29","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":64.0},"qualifying_outcomes":64,"scope":{"scope_id":"scope_345"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4627},"spend_usd":414.16}]`
- Evidence source IDs: `["ad-limit_707","ad-limit_708","case_63","outcome-report_1679","outcome-report_1682","scope_345","secondary-report_906"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_28 at scope_345 for $131.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $14.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_64

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_131","allocation_usd":120.0,"scope":{"scope_id":"scope_1089"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.17},"qualifying_outcomes":36,"scope":{"scope_id":"scope_1089"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8431},"spend_usd":294.12},{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.17},"qualifying_outcomes":36,"scope":{"scope_id":"scope_1089"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.3492},"spend_usd":294.12}]`
- Evidence source IDs: `["case_64","outcome-report_4142","scope_1089","secondary-report_2038"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_131 at scope_1089 for $120.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_65

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_58","allocation_usd":135.0,"scope":{"scope_id":"scope_347"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3583},"qualifying_outcomes":69,"scope":{"scope_id":"scope_347"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.375},"spend_usd":300.72},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8965},"qualifying_outcomes":51,"scope":{"scope_id":"scope_347"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.3023},"spend_usd":300.72}]`
- Evidence source IDs: `["case_65","outcome-report_1686","scope_347","secondary-report_909"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_58 at scope_347 for $135.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_67

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":155.0,"scope":{"scope_id":"scope_349"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":10080.0},"qualifying_outcomes":240,"scope":{"scope_id":"scope_349"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7377},"spend_usd":958.08},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4704.0},"qualifying_outcomes":112,"scope":{"scope_id":"scope_349"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.3158},"spend_usd":958.08}]`
- Evidence source IDs: `["case_67","outcome-report_1693","outcome-report_1696","scope_349","secondary-report_912"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_123 at scope_349 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_68

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_92","allocation_usd":125.0,"scope":{"scope_id":"scope_1092"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_92","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5427},"qualifying_outcomes":195,"scope":{"scope_id":"scope_1092"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":885.82},{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1945},"qualifying_outcomes":143,"scope":{"scope_id":"scope_1092"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.3529},"spend_usd":885.82}]`
- Evidence source IDs: `["case_68","outcome-report_4148","scope_1092","secondary-report_2041"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_92 at scope_1092 for $125.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_70

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_93","allocation_usd":62.0,"scope":{"scope_id":"scope_351"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_92","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1816},"qualifying_outcomes":19,"scope":{"scope_id":"scope_351"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8947},"spend_usd":79.45},{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.945},"qualifying_outcomes":10,"scope":{"scope_id":"scope_351"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":79.45}]`
- Evidence source IDs: `["ad-limit_73","case_70","outcome-report_1701","scope_351","secondary-report_916"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_93 at scope_351 for $62.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_71

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_201","allocation_usd":150.0,"scope":{"scope_id":"scope_1094"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_201","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8741},"qualifying_outcomes":177,"scope":{"scope_id":"scope_1094"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.3492},"spend_usd":685.71},{"ad_variant_id":"ad_200","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3126},"qualifying_outcomes":159,"scope":{"scope_id":"scope_1094"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":685.71}]`
- Evidence source IDs: `["ad-limit_817","ad-limit_820","case_71","outcome-report_4159","outcome-report_5235","scope_1094","secondary-report_2045"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $150. Fund ad_201 at scope_1094 for $150.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_72

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_85","allocation_usd":120.0,"scope":{"scope_id":"scope_1097"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2295},"qualifying_outcomes":147,"scope":{"scope_id":"scope_1097"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":768.74},{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.46},"qualifying_outcomes":119,"scope":{"scope_id":"scope_1097"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.8966},"spend_usd":768.74}]`
- Evidence source IDs: `["case_72","outcome-report_4163","scope_1097","secondary-report_2047"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_85 at scope_1097 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_73

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_135","allocation_usd":125.0,"scope":{"scope_id":"scope_1100"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.9084},"qualifying_outcomes":76,"scope":{"scope_id":"scope_1100"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":373.04},{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.2173},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1100"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8039},"spend_usd":373.04}]`
- Evidence source IDs: `["case_73","outcome-report_4172","scope_1100","secondary-report_2050"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_135 at scope_1100 for $125.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_74

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_128","allocation_usd":80.0,"scope":{"scope_id":"scope_352"}}]`
- Unallocated: $80.00
- Top decision metrics: `[{"ad_variant_id":"ad_127","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5255},"qualifying_outcomes":22,"scope":{"scope_id":"scope_352"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2727},"spend_usd":77.56},{"ad_variant_id":"ad_128","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.9662},"qualifying_outcomes":13,"scope":{"scope_id":"scope_352"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1081},"spend_usd":77.56}]`
- Evidence source IDs: `["ad-limit_74","case_74","outcome-report_1706","scope_352","secondary-report_918"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_128 at scope_352 for $80.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $80.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_75

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_54","allocation_usd":130.0,"scope":{"scope_id":"scope_1102"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":12.58},"qualifying_outcomes":40,"scope":{"scope_id":"scope_1102"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.7419},"spend_usd":503.2},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":12.58},"qualifying_outcomes":40,"scope":{"scope_id":"scope_1102"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":16.9811},"spend_usd":503.2}]`
- Evidence source IDs: `["ad-limit_637","ad-limit_638","case_75","outcome-report_4180","scope_1102","secondary-report_2053"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_54 at scope_1102 for $130.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_76

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_23","allocation_usd":135.0,"scope":{"scope_id":"scope_353"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.4275},"qualifying_outcomes":192,"scope":{"scope_id":"scope_353"},"secondary":{"limit":88.0,"meets_limit":true,"name":"approved_poster_share_of_qr_entries","operator":">=","status":"confirmed","unit":"percent","value":88.1818},"spend_usd":1234.08},{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.285},"qualifying_outcomes":288,"scope":{"scope_id":"scope_353"},"secondary":{"limit":88.0,"meets_limit":false,"name":"approved_poster_share_of_qr_entries","operator":">=","status":"confirmed","unit":"percent","value":83.3333},"spend_usd":1234.08}]`
- Evidence source IDs: `["case_76","outcome-report_1712","scope_353","secondary-report_2512"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_23 at scope_353 for $135.0. Plans use settled confirmed_eligible_gift_claim evidence and pass approved_poster_share_of_qr_entries >= 88% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_77

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_158","allocation_usd":120.0,"scope":{"scope_id":"scope_167"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_158","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4452},"qualifying_outcomes":162,"scope":{"scope_id":"scope_167"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":720.12},{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.2323},"qualifying_outcomes":78,"scope":{"scope_id":"scope_167"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":720.12}]`
- Evidence source IDs: `["case_77","outcome-report_1226","scope_167","secondary-report_676"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $120. Fund ad_158 at scope_167 for $120.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_78

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_219","allocation_usd":125.0,"scope":{"scope_id":"scope_1104"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_219","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.5275},"qualifying_outcomes":205,"scope":{"scope_id":"scope_1104"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0175},"spend_usd":518.14},{"ad_variant_id":"ad_218","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.8627},"qualifying_outcomes":181,"scope":{"scope_id":"scope_1104"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":518.14}]`
- Evidence source IDs: `["ad-limit_923","ad-limit_927","case_78","outcome-report_4186","outcome-report_5270","scope_1104","secondary-report_2056"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $125. Fund ad_219 at scope_1104 for $125.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_80

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_178","allocation_usd":140.0,"scope":{"scope_id":"scope_221"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_178","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4036},"qualifying_outcomes":84,"scope":{"scope_id":"scope_221"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.9524},"spend_usd":369.9},{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.8071},"qualifying_outcomes":42,"scope":{"scope_id":"scope_221"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.9901},"spend_usd":369.9}]`
- Evidence source IDs: `["case_80","outcome-report_1390","scope_221","secondary-report_762"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $140. Fund ad_178 at scope_221 for $140.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_81

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_124","allocation_usd":77.0,"scope":{"scope_id":"scope_355"}}]`
- Unallocated: $78.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":882.0},"qualifying_outcomes":21,"scope":{"scope_id":"scope_355"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":96.14},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":504.0},"qualifying_outcomes":12,"scope":{"scope_id":"scope_355"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8252},"spend_usd":96.14}]`
- Evidence source IDs: `["ad-limit_75","case_81","outcome-report_1718","scope_355","secondary-report_923"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_124 at scope_355 for $77.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $78.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_82

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_135","allocation_usd":72.0,"scope":{"scope_id":"scope_1381"}},{"ad_variant_id":"ad_136","allocation_usd":53.0,"scope":{"scope_id":"scope_1382"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0931},"qualifying_outcomes":80,"scope":{"scope_id":"scope_1381"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":407.45},{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.149},"qualifying_outcomes":50,"scope":{"scope_id":"scope_1382"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.4651},"spend_usd":407.45}]`
- Evidence source IDs: `["ad-limit_489","ad-limit_490","ad-limit_491","ad-limit_492","case_82","outcome-report_4988","outcome-report_4990","scope_1381","scope_1382","secondary-report_2387","secondary-report_2388"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_135 at scope_1381 for $72.0, Fund ad_136 at scope_1382 for $53.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_83

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_76","allocation_usd":77.0,"scope":{"scope_id":"scope_356"}}]`
- Unallocated: $78.00
- Top decision metrics: `[{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.5855},"qualifying_outcomes":66,"scope":{"scope_id":"scope_356"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.9292},"spend_usd":764.64},{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_356"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.5738},"spend_usd":643.86}]`
- Evidence source IDs: `["ad-limit_76","case_83","outcome-report_1723","scope_356","secondary-report_925"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $155. Fund ad_76 at scope_356 for $77.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $78.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_85

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_97","allocation_usd":130.0,"scope":{"scope_id":"scope_213"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6767},"qualifying_outcomes":84,"scope":{"scope_id":"scope_213"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.4737},"spend_usd":476.84},{"ad_variant_id":"ad_174","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.2438},"qualifying_outcomes":147,"scope":{"scope_id":"scope_213"},"secondary":{"limit":10.0,"meets_limit":null,"name":"seven_day_uninstall_rate","operator":"<=","status":"unavailable","unit":"percent","value":null},"spend_usd":476.84}]`
- Evidence source IDs: `["case_85","outcome-report_1364","scope_213","secondary-report_748"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $130. Fund ad_97 at scope_213 for $130.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_86

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_208","allocation_usd":160.0,"scope":{"scope_id":"scope_1106"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_208","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5812},"qualifying_outcomes":221,"scope":{"scope_id":"scope_1106"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5217},"spend_usd":791.44},{"ad_variant_id":"ad_209","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.0587},"qualifying_outcomes":195,"scope":{"scope_id":"scope_1106"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":791.44}]`
- Evidence source IDs: `["ad-limit_863","ad-limit_867","case_86","outcome-report_4192","outcome-report_5250","scope_1106","secondary-report_2059"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $160. Fund ad_208 at scope_1106 for $160.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_87

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_12","allocation_usd":65.0,"scope":{"scope_id":"scope_360"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_12","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.99},"qualifying_outcomes":13,"scope":{"scope_id":"scope_360"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8431},"spend_usd":77.87},{"ad_variant_id":"ad_13","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_360"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.377},"spend_usd":77.87}]`
- Evidence source IDs: `["ad-limit_77","case_87","outcome-report_1737","scope_360","secondary-report_931"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_12 at scope_360 for $65.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_88

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $166.00
- Allocations: `[{"ad_variant_id":"ad_01","allocation_usd":81.0,"scope":{"scope_id":"scope_289"}},{"ad_variant_id":"ad_05","allocation_usd":68.0,"scope":{"scope_id":"scope_290"}}]`
- Unallocated: $17.00
- Top decision metrics: `[{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3333},"qualifying_outcomes":21,"scope":{"scope_id":"scope_289"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":91.0},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0667},"qualifying_outcomes":15,"scope":{"scope_id":"scope_290"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8889},"spend_usd":91.0},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.25},"qualifying_outcomes":28,"scope":{"scope_id":"scope_289"},"secondary":{"limit":12.0,"meets_limit":false,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.2857},"spend_usd":91.0}]`
- Evidence source IDs: `["ad-limit_12","ad-limit_13","case_88","outcome-report_1505","outcome-report_1507","scope_289","scope_290","secondary-report_822","secondary-report_823"]`
- Comparison statuses: `[]`
- Rationale: Budget $166. Fund ad_01 at scope_289 for $81.0, Fund ad_05 at scope_290 for $68.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $17.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_89

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_33","allocation_usd":150.0,"scope":{"scope_id":"scope_154"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.1686},"qualifying_outcomes":84,"scope":{"scope_id":"scope_154"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.7379},"spend_usd":686.16},{"ad_variant_id":"ad_153","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.9722},"qualifying_outcomes":138,"scope":{"scope_id":"scope_154"},"secondary":{"limit":10.0,"meets_limit":null,"name":"eligible_case_return_rate","operator":"<=","status":"unavailable","unit":"percent","value":null},"spend_usd":686.16}]`
- Evidence source IDs: `["case_89","outcome-report_1184","scope_154","secondary-report_654"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $150. Fund ad_33 at scope_154 for $150.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_90

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":125.0,"scope":{"scope_id":"scope_683"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":38.0},"qualifying_outcomes":38,"scope":{"scope_id":"scope_683"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.2787},"spend_usd":188.62},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":22.0},"qualifying_outcomes":22,"scope":{"scope_id":"scope_683"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.3613},"spend_usd":188.62}]`
- Evidence source IDs: `["case_90","outcome-report_2861","scope_683","secondary-report_1427"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_09 at scope_683 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_91

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $174.00
- Allocations: `[{"ad_variant_id":"ad_58","allocation_usd":83.0,"scope":{"scope_id":"scope_313"}},{"ad_variant_id":"ad_61","allocation_usd":64.0,"scope":{"scope_id":"scope_314"}}]`
- Unallocated: $27.00
- Top decision metrics: `[{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1923},"qualifying_outcomes":26,"scope":{"scope_id":"scope_313"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.434},"spend_usd":109.0},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.45},"qualifying_outcomes":20,"scope":{"scope_id":"scope_314"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":109.0},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.303},"qualifying_outcomes":33,"scope":{"scope_id":"scope_313"},"secondary":{"limit":12.0,"meets_limit":false,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.7541},"spend_usd":109.0}]`
- Evidence source IDs: `["ad-limit_48","ad-limit_49","case_91","outcome-report_1577","outcome-report_1579","scope_313","scope_314","secondary-report_858","secondary-report_859"]`
- Comparison statuses: `[]`
- Rationale: Budget $174. Fund ad_58 at scope_313 for $83.0, Fund ad_61 at scope_314 for $64.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $27.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_93

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_215","allocation_usd":155.0,"scope":{"scope_id":"scope_1108"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_215","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.4486},"qualifying_outcomes":204,"scope":{"scope_id":"scope_1108"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.9701},"spend_usd":703.52},{"ad_variant_id":"ad_214","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9524},"qualifying_outcomes":178,"scope":{"scope_id":"scope_1108"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.7619},"spend_usd":703.52}]`
- Evidence source IDs: `["ad-limit_901","ad-limit_904","case_93","outcome-report_4200","outcome-report_5263","scope_1108","secondary-report_2063"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $155. Fund ad_215 at scope_1108 for $155.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_94

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_71","allocation_usd":150.0,"scope":{"scope_id":"scope_692"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0393},"qualifying_outcomes":70,"scope":{"scope_id":"scope_692"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8431},"spend_usd":492.75},{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":12.3187},"qualifying_outcomes":40,"scope":{"scope_id":"scope_690"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1395},"spend_usd":492.75}]`
- Evidence source IDs: `["case_94","outcome-report_2891","scope_690","scope_692","secondary-report_1442"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_71 at scope_692 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_99

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_67","allocation_usd":145.0,"scope":{"scope_id":"scope_1111"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5822},"qualifying_outcomes":252,"scope":{"scope_id":"scope_1111"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.4444},"spend_usd":1406.72},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.1771},"qualifying_outcomes":196,"scope":{"scope_id":"scope_1111"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.383},"spend_usd":1406.72}]`
- Evidence source IDs: `["case_99","outcome-report_4204","scope_1111","secondary-report_2065"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_67 at scope_1111 for $145.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_100

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_127","allocation_usd":75.0,"scope":{"scope_id":"scope_1383"}},{"ad_variant_id":"ad_128","allocation_usd":85.0,"scope":{"scope_id":"scope_1384"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_127","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7265},"qualifying_outcomes":140,"scope":{"scope_id":"scope_1383"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9755},"spend_usd":661.71},{"ad_variant_id":"ad_128","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.2715},"qualifying_outcomes":91,"scope":{"scope_id":"scope_1384"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.619},"spend_usd":661.71},{"ad_variant_id":"ad_129","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.3761},"qualifying_outcomes":196,"scope":{"scope_id":"scope_1383"},"secondary":{"limit":10.0,"meets_limit":false,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.3846},"spend_usd":661.71}]`
- Evidence source IDs: `["ad-limit_493","ad-limit_494","ad-limit_495","ad-limit_496","case_100","outcome-report_4992","outcome-report_4994","scope_1383","scope_1384","secondary-report_2389","secondary-report_2390"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $160. Fund ad_127 at scope_1383 for $75.0, Fund ad_128 at scope_1384 for $85.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_101

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_102","allocation_usd":135.0,"scope":{"scope_id":"scope_1113"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4048},"qualifying_outcomes":161,"scope":{"scope_id":"scope_1113"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":709.17},{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4048},"qualifying_outcomes":161,"scope":{"scope_id":"scope_1113"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.1724},"spend_usd":709.17}]`
- Evidence source IDs: `["ad-limit_649","ad-limit_650","case_101","outcome-report_4213","scope_1113","secondary-report_2068"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_102 at scope_1113 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_102

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_12","allocation_usd":65.0,"scope":{"scope_id":"scope_361"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_13","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.3632},"qualifying_outcomes":22,"scope":{"scope_id":"scope_361"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.377},"spend_usd":73.99},{"ad_variant_id":"ad_12","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6915},"qualifying_outcomes":13,"scope":{"scope_id":"scope_361"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8431},"spend_usd":73.99}]`
- Evidence source IDs: `["ad-limit_78","case_102","outcome-report_1742","scope_361","secondary-report_933"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_12 at scope_361 for $65.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_103

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_54","allocation_usd":130.0,"scope":{"scope_id":"scope_1115"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":13.15},"qualifying_outcomes":24,"scope":{"scope_id":"scope_1115"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.7419},"spend_usd":315.6},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":13.15},"qualifying_outcomes":24,"scope":{"scope_id":"scope_1115"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":16.9811},"spend_usd":315.6}]`
- Evidence source IDs: `["ad-limit_646","ad-limit_647","case_103","outcome-report_4219","scope_1115","secondary-report_2071"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $130. Fund ad_54 at scope_1115 for $130.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_106

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_117","allocation_usd":150.0,"scope":{"scope_id":"scope_1118"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1487},"qualifying_outcomes":195,"scope":{"scope_id":"scope_1118"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":1003.99},{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0209},"qualifying_outcomes":143,"scope":{"scope_id":"scope_1118"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":1003.99}]`
- Evidence source IDs: `["case_106","outcome-report_4225","scope_1118","secondary-report_2074"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_117 at scope_1118 for $150.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_107

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_156","allocation_usd":160.0,"scope":{"scope_id":"scope_160"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_156","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.4671},"qualifying_outcomes":168,"scope":{"scope_id":"scope_160"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.7619},"spend_usd":582.48},{"ad_variant_id":"ad_41","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.281},"qualifying_outcomes":80,"scope":{"scope_id":"scope_160"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.6957},"spend_usd":582.48}]`
- Evidence source IDs: `["case_107","outcome-report_1204","outcome-report_1206","scope_160","secondary-report_665","secondary-report_666"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $160. Fund ad_156 at scope_160 for $160.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_109

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_61","allocation_usd":67.0,"scope":{"scope_id":"scope_366"}}]`
- Unallocated: $68.00
- Top decision metrics: `[{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.3282},"qualifying_outcomes":44,"scope":{"scope_id":"scope_366"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.1124},"spend_usd":322.44},{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_366"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.3175},"spend_usd":271.52}]`
- Evidence source IDs: `["ad-limit_79","case_109","outcome-report_1760","scope_366","secondary-report_941"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $135. Fund ad_61 at scope_366 for $67.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $68.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_111

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_140","allocation_usd":130.0,"scope":{"scope_id":"scope_370"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5006},"qualifying_outcomes":80,"scope":{"scope_id":"scope_370"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":440.05},{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.191},"qualifying_outcomes":105,"scope":{"scope_id":"scope_370"},"secondary":{"limit":12.0,"meets_limit":false,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":13.0},"spend_usd":440.05}]`
- Evidence source IDs: `["case_111","outcome-report_1776","scope_370","secondary-report_947"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_140 at scope_370 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_112

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_172","allocation_usd":120.0,"scope":{"scope_id":"scope_204"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_172","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8532},"qualifying_outcomes":224,"scope":{"scope_id":"scope_204"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8496},"spend_usd":863.12},{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.7064},"qualifying_outcomes":112,"scope":{"scope_id":"scope_204"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":863.12}]`
- Evidence source IDs: `["case_112","outcome-report_1338","scope_204","secondary-report_735"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $120. Fund ad_172 at scope_204 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_113

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $174.00
- Allocations: `[{"ad_variant_id":"ad_58","allocation_usd":45.0,"scope":{"scope_id":"scope_311"}},{"ad_variant_id":"ad_61","allocation_usd":64.0,"scope":{"scope_id":"scope_312"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1923},"qualifying_outcomes":26,"scope":{"scope_id":"scope_311"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.434},"spend_usd":109.0},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.45},"qualifying_outcomes":20,"scope":{"scope_id":"scope_312"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":109.0},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.303},"qualifying_outcomes":33,"scope":{"scope_id":"scope_311"},"secondary":{"limit":12.0,"meets_limit":false,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.7541},"spend_usd":109.0}]`
- Evidence source IDs: `["ad-limit_45","ad-limit_46","case_113","outcome-report_1571","outcome-report_1573","scope_311","scope_312","secondary-report_855","secondary-report_856"]`
- Comparison statuses: `[]`
- Rationale: Budget $174. Fund ad_58 at scope_311 for $45.0, Fund ad_61 at scope_312 for $64.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_114

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_82","allocation_usd":80.0,"scope":{"scope_id":"scope_372"}}]`
- Unallocated: $80.00
- Top decision metrics: `[{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.4324},"qualifying_outcomes":21,"scope":{"scope_id":"scope_372"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8947},"spend_usd":114.08},{"ad_variant_id":"ad_82","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.5067},"qualifying_outcomes":12,"scope":{"scope_id":"scope_372"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5269},"spend_usd":114.08}]`
- Evidence source IDs: `["ad-limit_80","case_114","outcome-report_1781","scope_372","secondary-report_950"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_82 at scope_372 for $80.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $80.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_115

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":125.0,"scope":{"scope_id":"scope_704"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":128.0},"qualifying_outcomes":128,"scope":{"scope_id":"scope_704"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":1.9608},"spend_usd":801.44},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":80.0},"qualifying_outcomes":80,"scope":{"scope_id":"scope_705"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.5316},"spend_usd":801.44}]`
- Evidence source IDs: `["ad-limit_154","ad-limit_155","ad-limit_156","case_115","outcome-report_2930","scope_704","scope_705","secondary-report_1460"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_09 at scope_704 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_116

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_72","allocation_usd":150.0,"scope":{"scope_id":"scope_373"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.522},"qualifying_outcomes":90,"scope":{"scope_id":"scope_373"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":586.98},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.783},"qualifying_outcomes":60,"scope":{"scope_id":"scope_374"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":586.98}]`
- Evidence source IDs: `["case_116","outcome-report_1785","scope_373","scope_374","secondary-report_951"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_72 at scope_373 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_117

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_21","allocation_usd":135.0,"scope":{"scope_id":"scope_706"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1029},"qualifying_outcomes":153,"scope":{"scope_id":"scope_706"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.918},"spend_usd":627.75},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.75},"qualifying_outcomes":81,"scope":{"scope_id":"scope_706"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.4483},"spend_usd":627.75}]`
- Evidence source IDs: `["case_117","outcome-report_2934","scope_706","scope_707","secondary-report_1462"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_21 at scope_706 for $135.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_118

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_38","allocation_usd":77.0,"scope":{"scope_id":"scope_376"}}]`
- Unallocated: $78.00
- Top decision metrics: `[{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.395},"qualifying_outcomes":10,"scope":{"scope_id":"scope_376"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4945},"spend_usd":103.95},{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_376"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.1856},"spend_usd":103.95}]`
- Evidence source IDs: `["ad-limit_81","case_118","outcome-report_1792","scope_376","secondary-report_955"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_38 at scope_376 for $77.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $78.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_119

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_55","allocation_usd":65.0,"scope":{"scope_id":"scope_377"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.626},"qualifying_outcomes":30,"scope":{"scope_id":"scope_377"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":18.0556},"spend_usd":318.78},{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_377"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.6471},"spend_usd":268.44}]`
- Evidence source IDs: `["ad-limit_82","case_119","outcome-report_1797","scope_377","secondary-report_957"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $130. Fund ad_55 at scope_377 for $65.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_121

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $184.00
- Allocations: `[{"ad_variant_id":"ad_92","allocation_usd":52.0,"scope":{"scope_id":"scope_319"}},{"ad_variant_id":"ad_93","allocation_usd":70.0,"scope":{"scope_id":"scope_320"}}]`
- Unallocated: $62.00
- Top decision metrics: `[{"ad_variant_id":"ad_92","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5385},"qualifying_outcomes":26,"scope":{"scope_id":"scope_319"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5472},"spend_usd":92.0},{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.8421},"qualifying_outcomes":19,"scope":{"scope_id":"scope_320"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1633},"spend_usd":92.0},{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.7879},"qualifying_outcomes":33,"scope":{"scope_id":"scope_319"},"secondary":{"limit":10.0,"meets_limit":false,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":13.1148},"spend_usd":92.0}]`
- Evidence source IDs: `["ad-limit_57","ad-limit_58","case_121","outcome-report_1595","outcome-report_1597","scope_319","scope_320","secondary-report_867","secondary-report_868"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $184. Fund ad_92 at scope_319 for $52.0, Fund ad_93 at scope_320 for $70.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $62.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_122

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $176.00
- Allocations: `[{"ad_variant_id":"ad_102","allocation_usd":68.0,"scope":{"scope_id":"scope_325"}},{"ad_variant_id":"ad_101","allocation_usd":71.0,"scope":{"scope_id":"scope_326"}}]`
- Unallocated: $37.00
- Top decision metrics: `[{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0476},"qualifying_outcomes":21,"scope":{"scope_id":"scope_325"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.1667},"spend_usd":106.0},{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0667},"qualifying_outcomes":15,"scope":{"scope_id":"scope_326"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":106.0},{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7857},"qualifying_outcomes":28,"scope":{"scope_id":"scope_325"},"secondary":{"limit":8.0,"meets_limit":false,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.7143},"spend_usd":106.0}]`
- Evidence source IDs: `["ad-limit_66","ad-limit_67","case_122","outcome-report_1613","outcome-report_1615","scope_325","scope_326","secondary-report_876","secondary-report_877"]`
- Comparison statuses: `[]`
- Rationale: Budget $176. Fund ad_102 at scope_325 for $68.0, Fund ad_101 at scope_326 for $71.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $37.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_123

- Router: `creative_test_only` — Question asks for creative analysis or a future test rather than standard spend only.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_176","allocation_usd":135.0,"scope":{"scope_id":"scope_217"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_176","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7411},"qualifying_outcomes":162,"scope":{"scope_id":"scope_217"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5},"spend_usd":606.06},{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.77},"qualifying_outcomes":78,"scope":{"scope_id":"scope_217"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6038},"spend_usd":606.06}]`
- Evidence source IDs: `["case_123","outcome-report_1378","scope_217","secondary-report_756"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $135. Fund ad_176 at scope_217 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for creative analysis or a future test rather than standard spend only.

## case_124

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_114","allocation_usd":72.0,"scope":{"scope_id":"scope_381"}}]`
- Unallocated: $73.00
- Top decision metrics: `[{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.097},"qualifying_outcomes":50,"scope":{"scope_id":"scope_381"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4766},"spend_usd":454.85},{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_381"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":383.05}]`
- Evidence source IDs: `["ad-limit_83","case_124","outcome-report_1811","scope_381","secondary-report_963"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $145. Fund ad_114 at scope_381 for $72.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $73.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_126

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_199","allocation_usd":145.0,"scope":{"scope_id":"scope_1120"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_199","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2757},"qualifying_outcomes":152,"scope":{"scope_id":"scope_1120"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.4516},"spend_usd":801.9},{"ad_variant_id":"ad_198","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8109},"qualifying_outcomes":138,"scope":{"scope_id":"scope_1120"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.3529},"spend_usd":801.9}]`
- Evidence source IDs: `["ad-limit_803","ad-limit_807","case_126","outcome-report_4234","outcome-report_5230","scope_1120","secondary-report_2077"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $145. Fund ad_199 at scope_1120 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_127

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_197","allocation_usd":145.0,"scope":{"scope_id":"scope_1122"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_197","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.497},"qualifying_outcomes":80,"scope":{"scope_id":"scope_1122"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.4516},"spend_usd":599.76},{"ad_variant_id":"ad_196","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.2159},"qualifying_outcomes":73,"scope":{"scope_id":"scope_1122"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.3529},"spend_usd":599.76}]`
- Evidence source IDs: `["ad-limit_793","ad-limit_796","case_127","outcome-report_4242","outcome-report_5227","scope_1122","secondary-report_2081"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $145. Fund ad_197 at scope_1122 for $145.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_128

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":125.0,"scope":{"scope_id":"scope_133"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":91.0},"qualifying_outcomes":91,"scope":{"scope_id":"scope_133"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4945},"spend_usd":814.87},{"ad_variant_id":"ad_145","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":154.0},"qualifying_outcomes":154,"scope":{"scope_id":"scope_133"},"secondary":{"limit":6.0,"meets_limit":null,"name":"late_gift_fulfillment_rate","operator":"<=","status":"unavailable","unit":"percent","value":null},"spend_usd":814.87}]`
- Evidence source IDs: `["case_128","outcome-report_1120","scope_133","secondary-report_621"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $125. Fund ad_09 at scope_133 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_129

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_25","allocation_usd":70.0,"scope":{"scope_id":"scope_383"}}]`
- Unallocated: $70.00
- Top decision metrics: `[{"ad_variant_id":"ad_25","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.8427},"qualifying_outcomes":11,"scope":{"scope_id":"scope_383"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8252},"spend_usd":108.27},{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_383"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8333},"spend_usd":108.27}]`
- Evidence source IDs: `["ad-limit_84","case_129","outcome-report_1819","scope_383","secondary-report_966"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_25 at scope_383 for $70.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $70.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_131

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":125.0,"scope":{"scope_id":"scope_1125"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":200.0},"qualifying_outcomes":200,"scope":{"scope_id":"scope_1125"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.7027},"spend_usd":815.2},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":160.0},"qualifying_outcomes":160,"scope":{"scope_id":"scope_1125"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.0},"spend_usd":815.2}]`
- Evidence source IDs: `["case_131","outcome-report_4246","scope_1125","secondary-report_2083"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_09 at scope_1125 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_132

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":125.0,"scope":{"scope_id":"scope_1127"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":170.0},"qualifying_outcomes":170,"scope":{"scope_id":"scope_1127"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.1667},"spend_usd":790.8},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":170.0},"qualifying_outcomes":170,"scope":{"scope_id":"scope_1127"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.9412},"spend_usd":790.8}]`
- Evidence source IDs: `["case_132","outcome-report_4255","scope_1127","secondary-report_2086"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_09 at scope_1127 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_133

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_54","allocation_usd":130.0,"scope":{"scope_id":"scope_1130"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.604},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1130"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":18.4211},"spend_usd":276.24},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.755},"qualifying_outcomes":48,"scope":{"scope_id":"scope_1130"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.6863},"spend_usd":276.24}]`
- Evidence source IDs: `["case_133","outcome-report_4261","scope_1130","secondary-report_2089"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_54 at scope_1130 for $130.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_134

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_148","allocation_usd":135.0,"scope":{"scope_id":"scope_142"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_148","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.3744},"qualifying_outcomes":150,"scope":{"scope_id":"scope_142"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5421},"spend_usd":506.16},{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.6691},"qualifying_outcomes":66,"scope":{"scope_id":"scope_142"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2727},"spend_usd":506.16}]`
- Evidence source IDs: `["case_134","outcome-report_1150","scope_142","secondary-report_637"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $135. Fund ad_148 at scope_142 for $135.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_135

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_58","allocation_usd":135.0,"scope":{"scope_id":"scope_384"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.7006},"qualifying_outcomes":144,"scope":{"scope_id":"scope_384"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.375},"spend_usd":388.88},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.7188},"qualifying_outcomes":68,"scope":{"scope_id":"scope_384"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.3023},"spend_usd":388.88}]`
- Evidence source IDs: `["case_135","outcome-report_1823","outcome-report_1826","scope_384","secondary-report_967"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_58 at scope_384 for $135.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_138

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $181.00
- Allocations: `[{"ad_variant_id":"ad_21","allocation_usd":58.0,"scope":{"scope_id":"scope_295"}},{"ad_variant_id":"ad_23","allocation_usd":77.0,"scope":{"scope_id":"scope_296"}}]`
- Unallocated: $46.00
- Top decision metrics: `[{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.6667},"qualifying_outcomes":24,"scope":{"scope_id":"scope_295"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":112.0},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.2222},"qualifying_outcomes":18,"scope":{"scope_id":"scope_296"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":112.0},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.6129},"qualifying_outcomes":31,"scope":{"scope_id":"scope_295"},"secondary":{"limit":8.0,"meets_limit":false,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.1695},"spend_usd":112.0}]`
- Evidence source IDs: `["ad-limit_21","ad-limit_22","case_138","outcome-report_1523","outcome-report_1525","scope_295","scope_296","secondary-report_831","secondary-report_832"]`
- Comparison statuses: `[]`
- Rationale: Budget $181. Fund ad_21 at scope_295 for $58.0, Fund ad_23 at scope_296 for $77.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $46.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_139

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_42","allocation_usd":80.0,"scope":{"scope_id":"scope_386"}}]`
- Unallocated: $80.00
- Top decision metrics: `[{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.62},"qualifying_outcomes":11,"scope":{"scope_id":"scope_386"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":72.82},{"ad_variant_id":"ad_41","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_386"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":72.82}]`
- Evidence source IDs: `["ad-limit_85","case_139","outcome-report_1831","scope_386","secondary-report_971"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_42 at scope_386 for $80.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $80.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_140

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_113","allocation_usd":145.0,"scope":{"scope_id":"scope_1133"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5182},"qualifying_outcomes":102,"scope":{"scope_id":"scope_1133"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.3171},"spend_usd":460.86},{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.9085},"qualifying_outcomes":78,"scope":{"scope_id":"scope_1133"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.383},"spend_usd":460.86}]`
- Evidence source IDs: `["case_140","outcome-report_4270","scope_1133","secondary-report_2092"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_113 at scope_1133 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_141

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_101","allocation_usd":135.0,"scope":{"scope_id":"scope_387"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6169},"qualifying_outcomes":160,"scope":{"scope_id":"scope_387"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":898.7},{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.2795},"qualifying_outcomes":210,"scope":{"scope_id":"scope_387"},"secondary":{"limit":8.0,"meets_limit":false,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0},"spend_usd":898.7}]`
- Evidence source IDs: `["case_141","outcome-report_1837","scope_387","secondary-report_973"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_101 at scope_387 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_142

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_127","allocation_usd":160.0,"scope":{"scope_id":"scope_1136"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_127","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7373},"qualifying_outcomes":330,"scope":{"scope_id":"scope_1136"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1081},"spend_usd":1563.3},{"ad_variant_id":"ad_128","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.79},"qualifying_outcomes":270,"scope":{"scope_id":"scope_1136"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8125},"spend_usd":1563.3}]`
- Evidence source IDs: `["case_142","outcome-report_4279","scope_1136","secondary-report_2095"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_127 at scope_1136 for $160.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_143

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_113","allocation_usd":82.0,"scope":{"scope_id":"scope_1385"}},{"ad_variant_id":"ad_114","allocation_usd":63.0,"scope":{"scope_id":"scope_1386"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0818},"qualifying_outcomes":85,"scope":{"scope_id":"scope_1385"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":516.95},{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.3991},"qualifying_outcomes":55,"scope":{"scope_id":"scope_1386"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4468},"spend_usd":516.95}]`
- Evidence source IDs: `["ad-limit_497","ad-limit_498","ad-limit_499","ad-limit_500","case_143","outcome-report_4998","outcome-report_5000","scope_1385","scope_1386","secondary-report_2392","secondary-report_2393"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_113 at scope_1385 for $82.0, Fund ad_114 at scope_1386 for $63.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_145

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_92","allocation_usd":125.0,"scope":{"scope_id":"scope_389"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_92","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":612,"scope":{"scope_id":"scope_389"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":1480.87},{"ad_variant_id":"ad_93","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":289,"scope":{"scope_id":"scope_389"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0},"spend_usd":1480.87}]`
- Evidence source IDs: `["ad-limit_749","case_145","outcome-report_1841","outcome-report_1844","scope_389","secondary-report_975"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_92 at scope_389 for $125.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_147

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_55","allocation_usd":130.0,"scope":{"scope_id":"scope_391"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.49},"qualifying_outcomes":56,"scope":{"scope_id":"scope_391"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":18.0},"spend_usd":307.44},{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.0453},"qualifying_outcomes":76,"scope":{"scope_id":"scope_391"},"secondary":{"limit":20.0,"meets_limit":false,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":21.0},"spend_usd":307.44}]`
- Evidence source IDs: `["case_147","outcome-report_1850","scope_391","secondary-report_979"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_55 at scope_391 for $130.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_148

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_47","allocation_usd":60.0,"scope":{"scope_id":"scope_722"}}]`
- Unallocated: $60.00
- Top decision metrics: `[{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.2808},"qualifying_outcomes":60,"scope":{"scope_id":"scope_722"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7292},"spend_usd":496.85}]`
- Evidence source IDs: `["ad-limit_183","case_148","outcome-report_2975","scope_721","scope_722","secondary-report_1482"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_47 at scope_722 for $60.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $60.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_149

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_132","allocation_usd":60.0,"scope":{"scope_id":"scope_393"}}]`
- Unallocated: $60.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8163},"qualifying_outcomes":19,"scope":{"scope_id":"scope_393"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2848},"spend_usd":110.51},{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.051},"qualifying_outcomes":10,"scope":{"scope_id":"scope_393"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1395},"spend_usd":110.51}]`
- Evidence source IDs: `["ad-limit_86","case_149","outcome-report_1855","scope_393","secondary-report_982"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_132 at scope_393 for $60.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $60.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_150

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":62.0,"scope":{"scope_id":"scope_723"}},{"ad_variant_id":"ad_51","allocation_usd":35.0,"scope":{"scope_id":"scope_724"}}]`
- Unallocated: $28.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4784.0},"qualifying_outcomes":184,"scope":{"scope_id":"scope_723"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":589.2},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":3536.0},"qualifying_outcomes":136,"scope":{"scope_id":"scope_723"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4545},"spend_usd":589.2},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":2912.0},"qualifying_outcomes":112,"scope":{"scope_id":"scope_724"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4264},"spend_usd":626.0}]`
- Evidence source IDs: `["ad-limit_184","case_150","outcome-report_2977","outcome-report_2981","scope_723","scope_724","secondary-report_1483","secondary-report_1485"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_50 at scope_723 for $62.0, Fund ad_51 at scope_724 for $35.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $28.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_151

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_124","allocation_usd":155.0,"scope":{"scope_id":"scope_394"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":3234.0},"qualifying_outcomes":77,"scope":{"scope_id":"scope_394"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":541.24},{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4704.0},"qualifying_outcomes":112,"scope":{"scope_id":"scope_394"},"secondary":{"limit":8.0,"meets_limit":false,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0},"spend_usd":541.24}]`
- Evidence source IDs: `["case_151","outcome-report_1861","scope_394","secondary-report_984"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_124 at scope_394 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_152

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_33","allocation_usd":150.0,"scope":{"scope_id":"scope_1139"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.2855},"qualifying_outcomes":100,"scope":{"scope_id":"scope_1139"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0606},"spend_usd":328.55},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1069},"qualifying_outcomes":80,"scope":{"scope_id":"scope_1139"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.8182},"spend_usd":328.55}]`
- Evidence source IDs: `["case_152","outcome-report_4287","scope_1139","secondary-report_2098"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_33 at scope_1139 for $150.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_153

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $196.00
- Allocations: `[{"ad_variant_id":"ad_54","allocation_usd":80.0,"scope":{"scope_id":"scope_309"}},{"ad_variant_id":"ad_55","allocation_usd":73.0,"scope":{"scope_id":"scope_310"}}]`
- Unallocated: $43.00
- Top decision metrics: `[{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.08},"qualifying_outcomes":25,"scope":{"scope_id":"scope_309"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.3077},"spend_usd":102.0},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1},"qualifying_outcomes":20,"scope":{"scope_id":"scope_310"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":18.0},"spend_usd":102.0},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1875},"qualifying_outcomes":32,"scope":{"scope_id":"scope_309"},"secondary":{"limit":20.0,"meets_limit":false,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":23.3333},"spend_usd":102.0}]`
- Evidence source IDs: `["ad-limit_42","ad-limit_43","case_153","outcome-report_1565","outcome-report_1567","scope_309","scope_310","secondary-report_852","secondary-report_853"]`
- Comparison statuses: `[]`
- Rationale: Budget $196. Fund ad_54 at scope_309 for $80.0, Fund ad_55 at scope_310 for $73.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $43.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_155

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":155.0,"scope":{"scope_id":"scope_398"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":6720.0},"qualifying_outcomes":160,"scope":{"scope_id":"scope_398"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7377},"spend_usd":856.88},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4704.0},"qualifying_outcomes":112,"scope":{"scope_id":"scope_398"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.3158},"spend_usd":856.88}]`
- Evidence source IDs: `["case_155","outcome-report_1872","scope_398","secondary-report_989"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_123 at scope_398 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_156

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":62.0,"scope":{"scope_id":"scope_725"}},{"ad_variant_id":"ad_11","allocation_usd":35.0,"scope":{"scope_id":"scope_726"}}]`
- Unallocated: $28.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":187.0},"qualifying_outcomes":187,"scope":{"scope_id":"scope_725"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.4096},"spend_usd":1090.65},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":121.0},"qualifying_outcomes":121,"scope":{"scope_id":"scope_725"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.7037},"spend_usd":1090.65},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":88.0},"qualifying_outcomes":88,"scope":{"scope_id":"scope_726"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.4483},"spend_usd":1158.85}]`
- Evidence source IDs: `["ad-limit_186","case_156","outcome-report_2984","outcome-report_2988","scope_725","scope_726","secondary-report_1486","secondary-report_1488"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_09 at scope_725 for $62.0, Fund ad_11 at scope_726 for $35.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $28.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_157

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_97","allocation_usd":130.0,"scope":{"scope_id":"scope_1141"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5016},"qualifying_outcomes":114,"scope":{"scope_id":"scope_1141"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":513.18},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5016},"qualifying_outcomes":114,"scope":{"scope_id":"scope_1141"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0175},"spend_usd":513.18}]`
- Evidence source IDs: `["case_157","outcome-report_4295","scope_1141","secondary-report_2101"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_97 at scope_1141 for $130.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_158

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":155.0,"scope":{"scope_id":"scope_1387"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4840.0},"qualifying_outcomes":220,"scope":{"scope_id":"scope_1387"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.1282},"spend_usd":996.93},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4400.0},"qualifying_outcomes":176,"scope":{"scope_id":"scope_1387"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.1667},"spend_usd":996.93}]`
- Evidence source IDs: `["case_158","outcome-report_5002","scope_1387","secondary-report_2394"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_123 at scope_1387 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_160

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_21","allocation_usd":135.0,"scope":{"scope_id":"scope_1144"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.11},"qualifying_outcomes":140,"scope":{"scope_id":"scope_1144"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.0},"spend_usd":1135.4},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.354},"qualifying_outcomes":100,"scope":{"scope_id":"scope_1144"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7692},"spend_usd":1135.4}]`
- Evidence source IDs: `["case_160","outcome-report_4301","scope_1144","secondary-report_2104"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_21 at scope_1144 for $135.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_161

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_92","allocation_usd":125.0,"scope":{"scope_id":"scope_208"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_92","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.8285},"qualifying_outcomes":65,"scope":{"scope_id":"scope_208"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.3458},"spend_usd":638.85},{"ad_variant_id":"ad_173","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.147},"qualifying_outcomes":203,"scope":{"scope_id":"scope_208"},"secondary":{"limit":10.0,"meets_limit":false,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.8245},"spend_usd":638.85}]`
- Evidence source IDs: `["case_161","outcome-report_1350","scope_208","secondary-report_741"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $125. Fund ad_92 at scope_208 for $125.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_162

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_75","allocation_usd":155.0,"scope":{"scope_id":"scope_1146"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.3283},"qualifying_outcomes":72,"scope":{"scope_id":"scope_1146"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.0},"spend_usd":455.64},{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.3283},"qualifying_outcomes":72,"scope":{"scope_id":"scope_1146"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.2857},"spend_usd":455.64}]`
- Evidence source IDs: `["ad-limit_685","ad-limit_686","case_162","outcome-report_4310","scope_1146","secondary-report_2107"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_75 at scope_1146 for $155.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_164

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_01","allocation_usd":120.0,"scope":{"scope_id":"scope_400"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.2366},"qualifying_outcomes":50,"scope":{"scope_id":"scope_400"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.3023},"spend_usd":111.83},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.5782},"qualifying_outcomes":17,"scope":{"scope_id":"scope_400"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.6154},"spend_usd":111.83}]`
- Evidence source IDs: `["case_164","outcome-report_1879","outcome-report_5212","scope_400","secondary-report_992"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_01 at scope_400 for $120.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_165

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_135","allocation_usd":72.0,"scope":{"scope_id":"scope_1388"}},{"ad_variant_id":"ad_136","allocation_usd":53.0,"scope":{"scope_id":"scope_1389"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5631},"qualifying_outcomes":96,"scope":{"scope_id":"scope_1388"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":438.06},{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.301},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1389"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.4651},"spend_usd":438.06}]`
- Evidence source IDs: `["ad-limit_501","ad-limit_502","ad-limit_503","ad-limit_504","case_165","outcome-report_5006","outcome-report_5008","scope_1388","scope_1389","secondary-report_2396","secondary-report_2397"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_135 at scope_1388 for $72.0, Fund ad_136 at scope_1389 for $53.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_166

- Router: `creative_test_only` — Question asks for creative analysis or a future test rather than standard spend only.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_179","allocation_usd":145.0,"scope":{"scope_id":"scope_223"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_179","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.668},"qualifying_outcomes":225,"scope":{"scope_id":"scope_223"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.5366},"spend_usd":1050.3},{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.6091},"qualifying_outcomes":99,"scope":{"scope_id":"scope_223"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8},"spend_usd":1050.3}]`
- Evidence source IDs: `["case_166","outcome-report_1396","scope_223","secondary-report_765"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $145. Fund ad_179 at scope_223 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for creative analysis or a future test rather than standard spend only.

## case_168

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_29","allocation_usd":72.0,"scope":{"scope_id":"scope_404"}}]`
- Unallocated: $73.00
- Top decision metrics: `[{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.3158},"qualifying_outcomes":60,"scope":{"scope_id":"scope_404"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5472},"spend_usd":558.95},{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_404"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.874},"spend_usd":470.7}]`
- Evidence source IDs: `["ad-limit_87","case_168","outcome-report_1893","scope_404","secondary-report_999"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $145. Fund ad_29 at scope_404 for $72.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $73.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_169

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_47","allocation_usd":120.0,"scope":{"scope_id":"scope_733"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.6795},"qualifying_outcomes":63,"scope":{"scope_id":"scope_733"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.2937},"spend_usd":231.81},{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.6587},"qualifying_outcomes":24,"scope":{"scope_id":"scope_733"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.6338},"spend_usd":231.81}]`
- Evidence source IDs: `["case_169","outcome-report_3013","scope_732","scope_733","secondary-report_1500"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_47 at scope_733 for $120.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_170

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_107","allocation_usd":140.0,"scope":{"scope_id":"scope_1149"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7539},"qualifying_outcomes":90,"scope":{"scope_id":"scope_1149"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":427.85},{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1121},"qualifying_outcomes":70,"scope":{"scope_id":"scope_1149"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":427.85}]`
- Evidence source IDs: `["case_170","outcome-report_4316","scope_1149","secondary-report_2110"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_107 at scope_1149 for $140.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_171

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_67","allocation_usd":145.0,"scope":{"scope_id":"scope_1151"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5965},"qualifying_outcomes":119,"scope":{"scope_id":"scope_1151"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.0},"spend_usd":546.98},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5965},"qualifying_outcomes":119,"scope":{"scope_id":"scope_1151"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":546.98}]`
- Evidence source IDs: `["case_171","outcome-report_4325","scope_1151","secondary-report_2113"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_67 at scope_1151 for $145.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_172

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_76","allocation_usd":77.0,"scope":{"scope_id":"scope_406"}}]`
- Unallocated: $78.00
- Top decision metrics: `[{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":12.1145},"qualifying_outcomes":44,"scope":{"scope_id":"scope_406"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.9292},"spend_usd":533.04},{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_406"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.5738},"spend_usd":448.88}]`
- Evidence source IDs: `["ad-limit_88","case_172","outcome-report_1901","scope_406","secondary-report_1002"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $155. Fund ad_76 at scope_406 for $77.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $78.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_173

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_68","allocation_usd":145.0,"scope":{"scope_id":"scope_736"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4267},"qualifying_outcomes":210,"scope":{"scope_id":"scope_736"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3763},"spend_usd":929.6},{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.62},"qualifying_outcomes":80,"scope":{"scope_id":"scope_736"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":929.6}]`
- Evidence source IDs: `["case_173","outcome-report_3025","scope_736","secondary-report_1506"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_68 at scope_736 for $145.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_175

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_140","allocation_usd":130.0,"scope":{"scope_id":"scope_742"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.3192},"qualifying_outcomes":182,"scope":{"scope_id":"scope_742"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":604.1},{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.6385},"qualifying_outcomes":91,"scope":{"scope_id":"scope_742"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0775},"spend_usd":604.1}]`
- Evidence source IDs: `["case_175","outcome-report_3049","scope_742","secondary-report_1518"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_140 at scope_742 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_176

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_41","allocation_usd":160.0,"scope":{"scope_id":"scope_1154"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_41","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1813},"qualifying_outcomes":195,"scope":{"scope_id":"scope_1154"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":1205.36},{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.4291},"qualifying_outcomes":143,"scope":{"scope_id":"scope_1154"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9365},"spend_usd":1205.36}]`
- Evidence source IDs: `["case_176","outcome-report_4331","scope_1154","secondary-report_2116"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_41 at scope_1154 for $160.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_177

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_51","allocation_usd":62.0,"scope":{"scope_id":"scope_408"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":572.0},"qualifying_outcomes":22,"scope":{"scope_id":"scope_408"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0606},"spend_usd":119.68},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":338.0},"qualifying_outcomes":13,"scope":{"scope_id":"scope_408"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.6818},"spend_usd":119.68}]`
- Evidence source IDs: `["ad-limit_89","case_177","outcome-report_1909","scope_408","secondary-report_1005"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_51 at scope_408 for $62.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_178

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_46","allocation_usd":120.0,"scope":{"scope_id":"scope_744"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7124},"qualifying_outcomes":68,"scope":{"scope_id":"scope_744"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.7619},"spend_usd":320.44},{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.9011},"qualifying_outcomes":36,"scope":{"scope_id":"scope_744"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":320.44}]`
- Evidence source IDs: `["case_178","outcome-report_3055","scope_744","scope_745","secondary-report_1521"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_46 at scope_744 for $120.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_179

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":125.0,"scope":{"scope_id":"scope_409"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":198.0},"qualifying_outcomes":198,"scope":{"scope_id":"scope_409"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":870.39},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":153.0},"qualifying_outcomes":153,"scope":{"scope_id":"scope_409"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.0},"spend_usd":870.39}]`
- Evidence source IDs: `["case_179","outcome-report_1913","scope_409","secondary-report_1006"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_09 at scope_409 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_180

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":125.0,"scope":{"scope_id":"scope_411"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":5434.0},"qualifying_outcomes":209,"scope":{"scope_id":"scope_411"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":1048.08},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4004.0},"qualifying_outcomes":154,"scope":{"scope_id":"scope_411"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":1048.08}]`
- Evidence source IDs: `["case_180","outcome-report_1919","scope_411","secondary-report_1009"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_50 at scope_411 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_182

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $196.00
- Allocations: `[{"ad_variant_id":"ad_54","allocation_usd":60.0,"scope":{"scope_id":"scope_307"}},{"ad_variant_id":"ad_55","allocation_usd":73.0,"scope":{"scope_id":"scope_308"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.08},"qualifying_outcomes":25,"scope":{"scope_id":"scope_307"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.3077},"spend_usd":102.0},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1},"qualifying_outcomes":20,"scope":{"scope_id":"scope_308"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":18.0},"spend_usd":102.0},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1875},"qualifying_outcomes":32,"scope":{"scope_id":"scope_307"},"secondary":{"limit":20.0,"meets_limit":false,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":23.3333},"spend_usd":102.0}]`
- Evidence source IDs: `["ad-limit_39","ad-limit_40","case_182","outcome-report_1559","outcome-report_1561","scope_307","scope_308","secondary-report_849","secondary-report_850"]`
- Comparison statuses: `[]`
- Rationale: Budget $196. Fund ad_54 at scope_307 for $60.0, Fund ad_55 at scope_308 for $73.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_183

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":125.0,"scope":{"scope_id":"scope_749"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":3432.0},"qualifying_outcomes":132,"scope":{"scope_id":"scope_749"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.5714},"spend_usd":606.42},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":2184.0},"qualifying_outcomes":84,"scope":{"scope_id":"scope_749"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":606.42}]`
- Evidence source IDs: `["case_183","outcome-report_3074","scope_749","scope_750","secondary-report_1530"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_50 at scope_749 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_184

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_169","allocation_usd":155.0,"scope":{"scope_id":"scope_196"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_169","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7073},"qualifying_outcomes":156,"scope":{"scope_id":"scope_196"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.3554},"spend_usd":734.34},{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.1992},"qualifying_outcomes":72,"scope":{"scope_id":"scope_196"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":16.6667},"spend_usd":734.34}]`
- Evidence source IDs: `["case_184","outcome-report_1314","scope_196","secondary-report_722"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $155. Fund ad_169 at scope_196 for $155.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_188

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_33","allocation_usd":150.0,"scope":{"scope_id":"scope_1156"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.215},"qualifying_outcomes":128,"scope":{"scope_id":"scope_1156"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":539.52},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.215},"qualifying_outcomes":128,"scope":{"scope_id":"scope_1156"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5472},"spend_usd":539.52}]`
- Evidence source IDs: `["ad-limit_664","ad-limit_665","case_188","outcome-report_4340","scope_1156","secondary-report_2119"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_33 at scope_1156 for $150.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_189

- Router: `pending_evidence` — Question asks how later or pending evidence affects today's decision.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_139","allocation_usd":130.0,"scope":{"scope_id":"scope_415"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.4534},"qualifying_outcomes":228,"scope":{"scope_id":"scope_415"},"secondary":{"limit":82.0,"meets_limit":true,"name":"correct_practice_org_share_of_workflow_starts","operator":">=","status":"confirmed","unit":"percent","value":83.3333},"spend_usd":559.38},{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1794},"qualifying_outcomes":108,"scope":{"scope_id":"scope_415"},"secondary":{"limit":82.0,"meets_limit":null,"name":"correct_practice_org_share_of_workflow_starts","operator":">=","status":"unavailable","unit":"percent","value":null},"spend_usd":559.38}]`
- Evidence source IDs: `["case_189","outcome-report_1931","outcome-report_1934","scope_415","secondary-report_2516"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_139 at scope_415 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass correct_practice_org_share_of_workflow_starts >= 82% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks how later or pending evidence affects today's decision.

## case_190

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_102","allocation_usd":135.0,"scope":{"scope_id":"scope_1159"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3274},"qualifying_outcomes":152,"scope":{"scope_id":"scope_1159"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.3478},"spend_usd":657.76},{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.4813},"qualifying_outcomes":120,"scope":{"scope_id":"scope_1159"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":657.76}]`
- Evidence source IDs: `["case_190","outcome-report_4346","scope_1159","secondary-report_2122"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_102 at scope_1159 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_191

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_118","allocation_usd":75.0,"scope":{"scope_id":"scope_757"}}]`
- Unallocated: $75.00
- Top decision metrics: `[{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8867},"qualifying_outcomes":165,"scope":{"scope_id":"scope_757"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.7619},"spend_usd":971.3}]`
- Evidence source IDs: `["ad-limit_203","case_191","outcome-report_3099","scope_756","scope_757","secondary-report_1542"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_118 at scope_757 for $75.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $75.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_192

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_201","allocation_usd":150.0,"scope":{"scope_id":"scope_1161"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_201","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.8632},"qualifying_outcomes":141,"scope":{"scope_id":"scope_1161"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.3492},"spend_usd":685.71},{"ad_variant_id":"ad_200","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5749},"qualifying_outcomes":123,"scope":{"scope_id":"scope_1161"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":685.71}]`
- Evidence source IDs: `["ad-limit_823","ad-limit_826","case_192","outcome-report_4356","outcome-report_5237","scope_1161","secondary-report_2126"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $150. Fund ad_201 at scope_1161 for $150.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_193

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_102","allocation_usd":135.0,"scope":{"scope_id":"scope_1164"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9232},"qualifying_outcomes":152,"scope":{"scope_id":"scope_1164"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.3478},"spend_usd":596.32},{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.9693},"qualifying_outcomes":120,"scope":{"scope_id":"scope_1164"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":596.32}]`
- Evidence source IDs: `["case_193","outcome-report_4360","scope_1164","secondary-report_2128"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_102 at scope_1164 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_195

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_127","allocation_usd":60.0,"scope":{"scope_id":"scope_1390"}},{"ad_variant_id":"ad_128","allocation_usd":90.0,"scope":{"scope_id":"scope_1391"}}]`
- Unallocated: $10.00
- Top decision metrics: `[{"ad_variant_id":"ad_127","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.9795},"qualifying_outcomes":320,"scope":{"scope_id":"scope_1390"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9755},"spend_usd":1593.44},{"ad_variant_id":"ad_128","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.6608},"qualifying_outcomes":208,"scope":{"scope_id":"scope_1391"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.619},"spend_usd":1593.44},{"ad_variant_id":"ad_129","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5568},"qualifying_outcomes":448,"scope":{"scope_id":"scope_1390"},"secondary":{"limit":10.0,"meets_limit":false,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.3846},"spend_usd":1593.44}]`
- Evidence source IDs: `["ad-limit_505","ad-limit_506","ad-limit_507","ad-limit_508","case_195","outcome-report_5010","outcome-report_5012","scope_1390","scope_1391","secondary-report_2398","secondary-report_2399"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $160. Fund ad_127 at scope_1390 for $60.0, Fund ad_128 at scope_1391 for $90.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $10.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_196

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_170","allocation_usd":160.0,"scope":{"scope_id":"scope_198"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_170","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1023},"qualifying_outcomes":132,"scope":{"scope_id":"scope_198"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":673.5},{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.6346},"qualifying_outcomes":78,"scope":{"scope_id":"scope_198"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8496},"spend_usd":673.5}]`
- Evidence source IDs: `["case_196","outcome-report_1320","scope_198","secondary-report_725"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $160. Fund ad_170 at scope_198 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_197

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_75","allocation_usd":69.0,"scope":{"scope_id":"scope_417"}}]`
- Unallocated: $86.00
- Top decision metrics: `[{"ad_variant_id":"ad_75","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":130.0},"qualifying_outcomes":130,"scope":{"scope_id":"scope_417"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.6627},"spend_usd":432.6},{"ad_variant_id":"ad_76","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":100.0},"qualifying_outcomes":100,"scope":{"scope_id":"scope_417"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.3061},"spend_usd":432.6}]`
- Evidence source IDs: `["ad-limit_725","ad-limit_726","case_197","outcome-report_1938","scope_417","secondary-report_1018"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_75 at scope_417 for $69.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $86.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_198

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_81","allocation_usd":160.0,"scope":{"scope_id":"scope_1167"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9862},"qualifying_outcomes":315,"scope":{"scope_id":"scope_1167"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":1255.65},{"ad_variant_id":"ad_82","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.9241},"qualifying_outcomes":255,"scope":{"scope_id":"scope_1167"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9365},"spend_usd":1255.65}]`
- Evidence source IDs: `["case_198","outcome-report_4368","scope_1167","secondary-report_2131"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_81 at scope_1167 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_199

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":125.0,"scope":{"scope_id":"scope_419"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":10920.0},"qualifying_outcomes":420,"scope":{"scope_id":"scope_419"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3435},"spend_usd":909.5},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":5200.0},"qualifying_outcomes":200,"scope":{"scope_id":"scope_419"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3333},"spend_usd":909.5}]`
- Evidence source IDs: `["case_199","outcome-report_1945","outcome-report_1948","scope_419","secondary-report_1021"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_50 at scope_419 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_200

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_81","allocation_usd":160.0,"scope":{"scope_id":"scope_200"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.1323},"qualifying_outcomes":78,"scope":{"scope_id":"scope_200"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8496},"spend_usd":790.32},{"ad_variant_id":"ad_170","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.9873},"qualifying_outcomes":132,"scope":{"scope_id":"scope_200"},"secondary":{"limit":10.0,"meets_limit":null,"name":"substitution_rate","operator":"<=","status":"unavailable","unit":"percent","value":null},"spend_usd":790.32}]`
- Evidence source IDs: `["case_200","outcome-report_1324","scope_200","secondary-report_727"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $160. Fund ad_81 at scope_200 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_201

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_41","allocation_usd":80.0,"scope":{"scope_id":"scope_760"}},{"ad_variant_id":"ad_42","allocation_usd":35.0,"scope":{"scope_id":"scope_761"}}]`
- Unallocated: $45.00
- Top decision metrics: `[{"ad_variant_id":"ad_41","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5471},"qualifying_outcomes":224,"scope":{"scope_id":"scope_760"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0588},"spend_usd":1242.56},{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.7075},"qualifying_outcomes":128,"scope":{"scope_id":"scope_760"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":1242.56},{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":16.502},"qualifying_outcomes":80,"scope":{"scope_id":"scope_761"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2464},"spend_usd":1320.16}]`
- Evidence source IDs: `["ad-limit_208","case_201","outcome-report_3105","outcome-report_3109","scope_760","scope_761","secondary-report_1545","secondary-report_1547"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_41 at scope_760 for $80.0, Fund ad_42 at scope_761 for $35.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $45.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_202

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":125.0,"scope":{"scope_id":"scope_421"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":105.0},"qualifying_outcomes":105,"scope":{"scope_id":"scope_421"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.8462},"spend_usd":590.05},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":75.0},"qualifying_outcomes":75,"scope":{"scope_id":"scope_421"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.1667},"spend_usd":590.05}]`
- Evidence source IDs: `["case_202","outcome-report_1952","scope_421","secondary-report_1024"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_09 at scope_421 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_205

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_63","allocation_usd":65.0,"scope":{"scope_id":"scope_1392"}},{"ad_variant_id":"ad_64","allocation_usd":75.0,"scope":{"scope_id":"scope_1393"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1308},"qualifying_outcomes":275,"scope":{"scope_id":"scope_1392"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.8037},"spend_usd":860.97},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3483},"qualifying_outcomes":198,"scope":{"scope_id":"scope_1393"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.6549},"spend_usd":860.97},{"ad_variant_id":"ad_164","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.3718},"qualifying_outcomes":363,"scope":{"scope_id":"scope_1392"},"secondary":{"limit":5.0,"meets_limit":false,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.5745},"spend_usd":860.97}]`
- Evidence source IDs: `["ad-limit_509","ad-limit_510","ad-limit_511","ad-limit_512","case_205","outcome-report_5016","outcome-report_5018","scope_1392","scope_1393","secondary-report_2401","secondary-report_2402"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $140. Fund ad_63 at scope_1392 for $65.0, Fund ad_64 at scope_1393 for $75.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_207

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_131","allocation_usd":70.0,"scope":{"scope_id":"scope_1394"}},{"ad_variant_id":"ad_132","allocation_usd":50.0,"scope":{"scope_id":"scope_1395"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8238},"qualifying_outcomes":126,"scope":{"scope_id":"scope_1394"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":733.8},{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.1533},"qualifying_outcomes":90,"scope":{"scope_id":"scope_1395"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.9444},"spend_usd":733.8}]`
- Evidence source IDs: `["ad-limit_513","ad-limit_514","ad-limit_515","ad-limit_516","case_207","outcome-report_5022","outcome-report_5024","scope_1394","scope_1395","secondary-report_2404","secondary-report_2405"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_131 at scope_1394 for $70.0, Fund ad_132 at scope_1395 for $50.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_208

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_28","allocation_usd":145.0,"scope":{"scope_id":"scope_766"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5845},"qualifying_outcomes":132,"scope":{"scope_id":"scope_766"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7143},"spend_usd":737.16},{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.7757},"qualifying_outcomes":84,"scope":{"scope_id":"scope_766"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2464},"spend_usd":737.16}]`
- Evidence source IDs: `["case_208","outcome-report_3123","scope_766","scope_767","secondary-report_1553"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_28 at scope_766 for $145.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_209

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_54","allocation_usd":130.0,"scope":{"scope_id":"scope_425"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.8364},"qualifying_outcomes":150,"scope":{"scope_id":"scope_425"},"secondary":{"limit":80.0,"meets_limit":true,"name":"target_company_share_of_booked_demos","operator":">=","status":"confirmed","unit":"percent","value":84.1667},"spend_usd":425.46},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7321},"qualifying_outcomes":114,"scope":{"scope_id":"scope_425"},"secondary":{"limit":80.0,"meets_limit":true,"name":"target_company_share_of_booked_demos","operator":">=","status":"confirmed","unit":"percent","value":82.5},"spend_usd":425.46}]`
- Evidence source IDs: `["case_209","outcome-report_1966","scope_425","secondary-report_2507"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_54 at scope_425 for $130.0. Plans use settled attended_qualified_token_spend_demo evidence and pass target_company_share_of_booked_demos >= 80% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_210

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_136","allocation_usd":62.0,"scope":{"scope_id":"scope_427"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":12.6918},"qualifying_outcomes":55,"scope":{"scope_id":"scope_427"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.4651},"spend_usd":698.05},{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_427"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.1562},"spend_usd":587.85}]`
- Evidence source IDs: `["ad-limit_90","case_210","outcome-report_1974","scope_427","secondary-report_1034"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $125. Fund ad_136 at scope_427 for $62.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_211

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_51","allocation_usd":125.0,"scope":{"scope_id":"scope_770"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":9464.0},"qualifying_outcomes":364,"scope":{"scope_id":"scope_770"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.5455},"spend_usd":1570.38},{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4732.0},"qualifying_outcomes":182,"scope":{"scope_id":"scope_770"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0241},"spend_usd":1570.38}]`
- Evidence source IDs: `["case_211","outcome-report_3141","scope_769","scope_770","secondary-report_1562"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_51 at scope_770 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_212

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":77.0,"scope":{"scope_id":"scope_772"}},{"ad_variant_id":"ad_124","allocation_usd":35.0,"scope":{"scope_id":"scope_773"}}]`
- Unallocated: $43.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":7392.0},"qualifying_outcomes":176,"scope":{"scope_id":"scope_772"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":1233.76},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4620.0},"qualifying_outcomes":110,"scope":{"scope_id":"scope_772"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":1233.76},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":3234.0},"qualifying_outcomes":77,"scope":{"scope_id":"scope_773"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.5455},"spend_usd":1310.87}]`
- Evidence source IDs: `["ad-limit_217","case_212","outcome-report_3149","outcome-report_3151","scope_772","scope_773","secondary-report_1566","secondary-report_1567"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_123 at scope_772 for $77.0, Fund ad_124 at scope_773 for $35.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $43.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_213

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_58","allocation_usd":135.0,"scope":{"scope_id":"scope_774"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.6668},"qualifying_outcomes":57,"scope":{"scope_id":"scope_774"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.7087},"spend_usd":209.01},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.3336},"qualifying_outcomes":33,"scope":{"scope_id":"scope_774"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.5263},"spend_usd":209.01}]`
- Evidence source IDs: `["case_213","outcome-report_3154","scope_774","secondary-report_1568"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_58 at scope_774 for $135.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_214

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_86","allocation_usd":120.0,"scope":{"scope_id":"scope_778"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1578},"qualifying_outcomes":230,"scope":{"scope_id":"scope_778"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.732},"spend_usd":956.3},{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.563},"qualifying_outcomes":100,"scope":{"scope_id":"scope_778"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.8966},"spend_usd":956.3}]`
- Evidence source IDs: `["case_214","outcome-report_3172","scope_778","secondary-report_1577"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_86 at scope_778 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_215

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_82","allocation_usd":160.0,"scope":{"scope_id":"scope_781"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_82","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1717},"qualifying_outcomes":115,"scope":{"scope_id":"scope_781"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5472},"spend_usd":479.75},{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.595},"qualifying_outcomes":50,"scope":{"scope_id":"scope_781"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.3171},"spend_usd":479.75}]`
- Evidence source IDs: `["case_215","outcome-report_3184","scope_781","secondary-report_1583"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_82 at scope_781 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_216

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_195","allocation_usd":160.0,"scope":{"scope_id":"scope_1169"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_195","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8579},"qualifying_outcomes":201,"scope":{"scope_id":"scope_1169"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5574},"spend_usd":775.44},{"ad_variant_id":"ad_194","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.381},"qualifying_outcomes":177,"scope":{"scope_id":"scope_1169"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4627},"spend_usd":775.44}]`
- Evidence source IDs: `["ad-limit_779","ad-limit_783","case_216","outcome-report_4377","outcome-report_5222","scope_1169","secondary-report_2134"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $160. Fund ad_195 at scope_1169 for $160.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_217

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_131","allocation_usd":120.0,"scope":{"scope_id":"scope_1172"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.1789},"qualifying_outcomes":72,"scope":{"scope_id":"scope_1172"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":516.88},{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.23},"qualifying_outcomes":56,"scope":{"scope_id":"scope_1172"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":516.88}]`
- Evidence source IDs: `["case_217","outcome-report_4383","scope_1172","secondary-report_2137"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_131 at scope_1172 for $120.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_218

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_81","allocation_usd":160.0,"scope":{"scope_id":"scope_429"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0824},"qualifying_outcomes":136,"scope":{"scope_id":"scope_429"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":691.2},{"ad_variant_id":"ad_82","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.2},"qualifying_outcomes":96,"scope":{"scope_id":"scope_429"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":691.2}]`
- Evidence source IDs: `["case_218","outcome-report_1981","scope_429","secondary-report_1036"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_81 at scope_429 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_219

- Router: `creative_test_only` — Question asks for creative analysis or a future test rather than standard spend only.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_13","allocation_usd":130.0,"scope":{"scope_id":"scope_137"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_13","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.4631},"qualifying_outcomes":104,"scope":{"scope_id":"scope_137"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.7302},"spend_usd":880.16},{"ad_variant_id":"ad_146","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.0017},"qualifying_outcomes":48,"scope":{"scope_id":"scope_137"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":528.08}]`
- Evidence source IDs: `["case_219","outcome-report_1134","scope_137","secondary-report_629"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $130. Fund ad_13 at scope_137 for $130.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for creative analysis or a future test rather than standard spend only.

## case_221

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_139","allocation_usd":75.0,"scope":{"scope_id":"scope_1396"}},{"ad_variant_id":"ad_140","allocation_usd":55.0,"scope":{"scope_id":"scope_1397"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.975},"qualifying_outcomes":120,"scope":{"scope_id":"scope_1396"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.1503},"spend_usd":717.0},{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.9667},"qualifying_outcomes":90,"scope":{"scope_id":"scope_1397"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.9286},"spend_usd":717.0}]`
- Evidence source IDs: `["ad-limit_517","ad-limit_518","ad-limit_519","ad-limit_520","case_221","outcome-report_5026","outcome-report_5028","scope_1396","scope_1397","secondary-report_2406","secondary-report_2407"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_139 at scope_1396 for $75.0, Fund ad_140 at scope_1397 for $55.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_222

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":125.0,"scope":{"scope_id":"scope_171"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":2184.0},"qualifying_outcomes":84,"scope":{"scope_id":"scope_171"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":742.62},{"ad_variant_id":"ad_159","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":3588.0},"qualifying_outcomes":138,"scope":{"scope_id":"scope_171"},"secondary":{"limit":8.0,"meets_limit":null,"name":"late_gift_delivery_rate","operator":"<=","status":"unavailable","unit":"percent","value":null},"spend_usd":742.62}]`
- Evidence source IDs: `["case_222","outcome-report_1236","scope_171","secondary-report_681"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $125. Fund ad_50 at scope_171 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_224

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_97","allocation_usd":45.0,"scope":{"scope_id":"scope_1398"}},{"ad_variant_id":"ad_98","allocation_usd":75.0,"scope":{"scope_id":"scope_1399"}}]`
- Unallocated: $10.00
- Top decision metrics: `[{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.504},"qualifying_outcomes":160,"scope":{"scope_id":"scope_1398"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":880.64},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.4677},"qualifying_outcomes":104,"scope":{"scope_id":"scope_1399"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.7568},"spend_usd":880.64},{"ad_variant_id":"ad_99","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9314},"qualifying_outcomes":224,"scope":{"scope_id":"scope_1398"},"secondary":{"limit":10.0,"meets_limit":false,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.0},"spend_usd":880.64}]`
- Evidence source IDs: `["ad-limit_521","ad-limit_522","ad-limit_523","ad-limit_524","case_224","outcome-report_5030","outcome-report_5032","scope_1398","scope_1399","secondary-report_2408","secondary-report_2409"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $130. Fund ad_97 at scope_1398 for $45.0, Fund ad_98 at scope_1399 for $75.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $10.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_225

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_71","allocation_usd":75.0,"scope":{"scope_id":"scope_432"}}]`
- Unallocated: $75.00
- Top decision metrics: `[{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.794},"qualifying_outcomes":10,"scope":{"scope_id":"scope_432"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9646},"spend_usd":67.94},{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_431"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.563},"spend_usd":67.94}]`
- Evidence source IDs: `["ad-limit_91","case_225","outcome-report_1988","scope_431","scope_432","secondary-report_1040"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_71 at scope_432 for $75.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $75.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_226

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_76","allocation_usd":155.0,"scope":{"scope_id":"scope_433"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.7065},"qualifying_outcomes":85,"scope":{"scope_id":"scope_433"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":16.0},"spend_usd":485.05},{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4095},"qualifying_outcomes":110,"scope":{"scope_id":"scope_433"},"secondary":{"limit":18.0,"meets_limit":false,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":19.0},"spend_usd":485.05}]`
- Evidence source IDs: `["case_226","outcome-report_1994","scope_433","secondary-report_1042"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_76 at scope_433 for $155.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_227

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_124","allocation_usd":77.0,"scope":{"scope_id":"scope_435"}}]`
- Unallocated: $78.00
- Top decision metrics: `[{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":504.0},"qualifying_outcomes":12,"scope":{"scope_id":"scope_435"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8252},"spend_usd":94.21},{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_435"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":94.21}]`
- Evidence source IDs: `["ad-limit_92","case_227","outcome-report_1999","scope_435","secondary-report_1045"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_124 at scope_435 for $77.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $78.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_228

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_199","allocation_usd":145.0,"scope":{"scope_id":"scope_1174"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_199","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.425},"qualifying_outcomes":108,"scope":{"scope_id":"scope_1174"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.4516},"spend_usd":801.9},{"ad_variant_id":"ad_198","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.5309},"qualifying_outcomes":94,"scope":{"scope_id":"scope_1174"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.3529},"spend_usd":801.9}]`
- Evidence source IDs: `["ad-limit_809","ad-limit_813","case_228","outcome-report_4391","outcome-report_5232","scope_1174","secondary-report_2140"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $145. Fund ad_199 at scope_1174 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_229

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_21","allocation_usd":135.0,"scope":{"scope_id":"scope_1177"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.0257},"qualifying_outcomes":126,"scope":{"scope_id":"scope_1177"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.0},"spend_usd":1011.24},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.236},"qualifying_outcomes":90,"scope":{"scope_id":"scope_1177"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7692},"spend_usd":1011.24}]`
- Evidence source IDs: `["case_229","outcome-report_4397","scope_1177","secondary-report_2143"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_21 at scope_1177 for $135.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_231

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_25","allocation_usd":140.0,"scope":{"scope_id":"scope_438"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_25","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2331},"qualifying_outcomes":48,"scope":{"scope_id":"scope_438"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":251.19},{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9871},"qualifying_outcomes":63,"scope":{"scope_id":"scope_438"},"secondary":{"limit":8.0,"meets_limit":false,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0},"spend_usd":251.19}]`
- Evidence source IDs: `["case_231","outcome-report_2012","scope_438","secondary-report_1050"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_25 at scope_438 for $140.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_232

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_101","allocation_usd":67.0,"scope":{"scope_id":"scope_440"}}]`
- Unallocated: $68.00
- Top decision metrics: `[{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.0108},"qualifying_outcomes":48,"scope":{"scope_id":"scope_440"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.9406},"spend_usd":480.52},{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_440"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":404.64}]`
- Evidence source IDs: `["ad-limit_93","case_232","outcome-report_2017","scope_440","secondary-report_1053"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $135. Fund ad_101 at scope_440 for $67.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $68.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_233

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $215.00
- Allocations: `[{"ad_variant_id":"ad_28","allocation_usd":96.0,"scope":{"scope_id":"scope_301"}},{"ad_variant_id":"ad_29","allocation_usd":75.0,"scope":{"scope_id":"scope_302"}}]`
- Unallocated: $44.00
- Top decision metrics: `[{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5769},"qualifying_outcomes":26,"scope":{"scope_id":"scope_301"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5472},"spend_usd":93.0},{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4286},"qualifying_outcomes":21,"scope":{"scope_id":"scope_302"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8431},"spend_usd":93.0},{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.8182},"qualifying_outcomes":33,"scope":{"scope_id":"scope_301"},"secondary":{"limit":10.0,"meets_limit":false,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":13.1148},"spend_usd":93.0}]`
- Evidence source IDs: `["ad-limit_30","ad-limit_31","case_233","outcome-report_1541","outcome-report_1543","scope_301","scope_302","secondary-report_840","secondary-report_841"]`
- Comparison statuses: `[]`
- Rationale: Budget $215. Fund ad_28 at scope_301 for $96.0, Fund ad_29 at scope_302 for $75.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $44.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_234

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_114","allocation_usd":145.0,"scope":{"scope_id":"scope_788"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2509},"qualifying_outcomes":230,"scope":{"scope_id":"scope_788"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":1207.7},{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":12.077},"qualifying_outcomes":100,"scope":{"scope_id":"scope_788"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8652},"spend_usd":1207.7}]`
- Evidence source IDs: `["case_234","outcome-report_3207","scope_787","scope_788","secondary-report_1594"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_114 at scope_788 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_235

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_55","allocation_usd":65.0,"scope":{"scope_id":"scope_442"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.862},"qualifying_outcomes":50,"scope":{"scope_id":"scope_442"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":18.0556},"spend_usd":493.1},{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_442"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.6471},"spend_usd":415.25}]`
- Evidence source IDs: `["ad-limit_94","case_235","outcome-report_2025","scope_442","secondary-report_1056"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $130. Fund ad_55 at scope_442 for $65.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_236

- Router: `creative_test_only` — Question asks for creative analysis or a future test rather than standard spend only.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_13","allocation_usd":105.0,"scope":{"scope_id":"scope_1179"}}]`
- Unallocated: $25.00
- Top decision metrics: `[{"ad_variant_id":"ad_13","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.4069},"qualifying_outcomes":104,"scope":{"scope_id":"scope_1179"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8431},"spend_usd":666.32},{"ad_variant_id":"ad_12","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.4069},"qualifying_outcomes":104,"scope":{"scope_id":"scope_1179"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5217},"spend_usd":666.32}]`
- Evidence source IDs: `["ad-limit_625","ad-limit_626","case_236","outcome-report_4406","scope_1179","secondary-report_2146"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_13 at scope_1179 for $105.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $25.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for creative analysis or a future test rather than standard spend only.

## case_237

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_21","allocation_usd":135.0,"scope":{"scope_id":"scope_1181"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1356},"qualifying_outcomes":108,"scope":{"scope_id":"scope_1181"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.0},"spend_usd":554.64},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1356},"qualifying_outcomes":108,"scope":{"scope_id":"scope_1181"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.5455},"spend_usd":554.64}]`
- Evidence source IDs: `["ad-limit_676","ad-limit_677","case_237","outcome-report_4412","scope_1181","secondary-report_2149"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_21 at scope_1181 for $135.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_238

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_98","allocation_usd":65.0,"scope":{"scope_id":"scope_444"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0065},"qualifying_outcomes":20,"scope":{"scope_id":"scope_444"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2464},"spend_usd":120.13},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.9209},"qualifying_outcomes":11,"scope":{"scope_id":"scope_444"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9545},"spend_usd":120.13}]`
- Evidence source IDs: `["ad-limit_95","case_238","outcome-report_2033","scope_444","secondary-report_1059"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_98 at scope_444 for $65.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_240

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_135","allocation_usd":125.0,"scope":{"scope_id":"scope_1184"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6},"qualifying_outcomes":76,"scope":{"scope_id":"scope_1184"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":425.6},{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0933},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1184"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8039},"spend_usd":425.6}]`
- Evidence source IDs: `["case_240","outcome-report_4418","scope_1184","secondary-report_2152"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_135 at scope_1184 for $125.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_241

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_210","allocation_usd":140.0,"scope":{"scope_id":"scope_1186"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_210","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.482},"qualifying_outcomes":225,"scope":{"scope_id":"scope_1186"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":558.46},{"ad_variant_id":"ad_211","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.7784},"qualifying_outcomes":201,"scope":{"scope_id":"scope_1186"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":558.46}]`
- Evidence source IDs: `["ad-limit_877","ad-limit_880","case_241","outcome-report_4429","outcome-report_5255","scope_1186","secondary-report_2156"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $140. Fund ad_210 at scope_1186 for $140.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_242

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_97","allocation_usd":130.0,"scope":{"scope_id":"scope_1188"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.2679},"qualifying_outcomes":133,"scope":{"scope_id":"scope_1188"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":567.63},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.2679},"qualifying_outcomes":133,"scope":{"scope_id":"scope_1188"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0175},"spend_usd":567.63}]`
- Evidence source IDs: `["case_242","outcome-report_4433","scope_1188","secondary-report_2158"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_97 at scope_1188 for $130.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_243

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":155.0,"scope":{"scope_id":"scope_447"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":8064.0},"qualifying_outcomes":192,"scope":{"scope_id":"scope_447"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":969.72},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":5544.0},"qualifying_outcomes":132,"scope":{"scope_id":"scope_447"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":969.72}]`
- Evidence source IDs: `["case_243","outcome-report_2043","scope_447","secondary-report_1063"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_123 at scope_447 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_244

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_150","allocation_usd":140.0,"scope":{"scope_id":"scope_146"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_150","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1046},"qualifying_outcomes":156,"scope":{"scope_id":"scope_146"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.8376},"spend_usd":484.32},{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.7267},"qualifying_outcomes":72,"scope":{"scope_id":"scope_146"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4468},"spend_usd":484.32}]`
- Evidence source IDs: `["case_244","outcome-report_1162","scope_146","secondary-report_643"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $140. Fund ad_150 at scope_146 for $140.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_245

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_33","allocation_usd":150.0,"scope":{"scope_id":"scope_449"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":230,"scope":{"scope_id":"scope_449"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6271},"spend_usd":661.25},{"ad_variant_id":"ad_34","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":110,"scope":{"scope_id":"scope_449"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2464},"spend_usd":661.25}]`
- Evidence source IDs: `["ad-limit_743","case_245","outcome-report_2049","outcome-report_2052","scope_449","secondary-report_1066"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_33 at scope_449 for $150.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_246

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_207","allocation_usd":125.0,"scope":{"scope_id":"scope_1190"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_207","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3811},"qualifying_outcomes":108,"scope":{"scope_id":"scope_1190"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.6957},"spend_usd":473.16},{"ad_variant_id":"ad_206","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.8779},"qualifying_outcomes":97,"scope":{"scope_id":"scope_1190"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.9552},"spend_usd":473.16}]`
- Evidence source IDs: `["ad-limit_853","ad-limit_856","case_246","outcome-report_4441","outcome-report_5247","scope_1190","secondary-report_2162"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $125. Fund ad_207 at scope_1190 for $125.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_247

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_131","allocation_usd":53.0,"scope":{"scope_id":"scope_451"}}]`
- Unallocated: $67.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":140.0},"qualifying_outcomes":140,"scope":{"scope_id":"scope_451"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9208},"spend_usd":590.1},{"ad_variant_id":"ad_132","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":98.0},"qualifying_outcomes":98,"scope":{"scope_id":"scope_451"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0423},"spend_usd":590.1}]`
- Evidence source IDs: `["ad-limit_731","ad-limit_732","case_247","outcome-report_2056","scope_451","secondary-report_1069"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_131 at scope_451 for $53.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $67.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_249

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_192","allocation_usd":130.0,"scope":{"scope_id":"scope_792"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_192","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.2969},"qualifying_outcomes":180,"scope":{"scope_id":"scope_792"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.1282},"spend_usd":593.44},{"ad_variant_id":"ad_193","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7098},"qualifying_outcomes":126,"scope":{"scope_id":"scope_792"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5421},"spend_usd":593.44}]`
- Evidence source IDs: `["ad-limit_767","ad-limit_771","case_249","outcome-report_3220","outcome-report_5218","scope_792","secondary-report_1600"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $130. Fund ad_192 at scope_792 for $130.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_250

- Router: `creative_test_only` — Question asks for creative analysis or a future test rather than standard spend only.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_161","allocation_usd":130.0,"scope":{"scope_id":"scope_175"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_161","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8808},"qualifying_outcomes":75,"scope":{"scope_id":"scope_175"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":19.0909},"spend_usd":291.06},{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.82},"qualifying_outcomes":33,"scope":{"scope_id":"scope_175"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":18.75},"spend_usd":291.06}]`
- Evidence source IDs: `["case_250","outcome-report_1250","scope_175","secondary-report_689"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $130. Fund ad_161 at scope_175 for $130.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for creative analysis or a future test rather than standard spend only.

## case_251

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_183","allocation_usd":160.0,"scope":{"scope_id":"scope_235"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_183","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7043},"qualifying_outcomes":161,"scope":{"scope_id":"scope_235"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.7719},"spend_usd":596.4},{"ad_variant_id":"ad_127","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0857},"qualifying_outcomes":98,"scope":{"scope_id":"scope_235"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.7912},"spend_usd":596.4}]`
- Evidence source IDs: `["case_251","outcome-report_1432","scope_235","secondary-report_785"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $160. Fund ad_183 at scope_235 for $160.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_253

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_68","allocation_usd":72.0,"scope":{"scope_id":"scope_453"}}]`
- Unallocated: $73.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7477},"qualifying_outcomes":22,"scope":{"scope_id":"scope_453"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":104.45},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.0346},"qualifying_outcomes":13,"scope":{"scope_id":"scope_453"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4054},"spend_usd":104.45}]`
- Evidence source IDs: `["ad-limit_96","case_253","outcome-report_2064","scope_453","secondary-report_1073"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_68 at scope_453 for $72.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $73.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_254

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_128","allocation_usd":80.0,"scope":{"scope_id":"scope_454"}}]`
- Unallocated: $80.00
- Top decision metrics: `[{"ad_variant_id":"ad_128","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.2877},"qualifying_outcomes":13,"scope":{"scope_id":"scope_454"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1081},"spend_usd":81.74},{"ad_variant_id":"ad_127","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_454"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2727},"spend_usd":81.74}]`
- Evidence source IDs: `["ad-limit_97","case_254","outcome-report_2069","scope_454","secondary-report_1075"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_128 at scope_454 for $80.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $80.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_255

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_61","allocation_usd":135.0,"scope":{"scope_id":"scope_798"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.79},"qualifying_outcomes":92,"scope":{"scope_id":"scope_798"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8765},"spend_usd":256.68},{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.417},"qualifying_outcomes":40,"scope":{"scope_id":"scope_798"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.375},"spend_usd":256.68}]`
- Evidence source IDs: `["case_255","outcome-report_3242","scope_798","secondary-report_1611"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_61 at scope_798 for $135.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_256

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_86","allocation_usd":60.0,"scope":{"scope_id":"scope_800"}},{"ad_variant_id":"ad_86","allocation_usd":35.0,"scope":{"scope_id":"scope_801"}}]`
- Unallocated: $25.00
- Top decision metrics: `[{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.0776},"qualifying_outcomes":252,"scope":{"scope_id":"scope_800"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":1027.56},{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.7087},"qualifying_outcomes":180,"scope":{"scope_id":"scope_800"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6471},"spend_usd":1027.56},{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.5825},"qualifying_outcomes":144,"scope":{"scope_id":"scope_801"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":1091.88}]`
- Evidence source IDs: `["ad-limit_230","case_256","outcome-report_3248","outcome-report_3252","scope_800","scope_801","secondary-report_1614","secondary-report_1616"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_86 at scope_800 for $60.0, Fund ad_86 at scope_801 for $35.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $25.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_257

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_63","allocation_usd":140.0,"scope":{"scope_id":"scope_1192"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.7485},"qualifying_outcomes":78,"scope":{"scope_id":"scope_1192"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":1.6667},"spend_usd":604.38},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.7485},"qualifying_outcomes":78,"scope":{"scope_id":"scope_1192"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.2727},"spend_usd":604.38}]`
- Evidence source IDs: `["case_257","outcome-report_4445","scope_1192","secondary-report_2164"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_63 at scope_1192 for $140.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_258

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_108","allocation_usd":70.0,"scope":{"scope_id":"scope_802"}},{"ad_variant_id":"ad_108","allocation_usd":35.0,"scope":{"scope_id":"scope_803"}}]`
- Unallocated: $35.00
- Top decision metrics: `[{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.04},"qualifying_outcomes":80,"scope":{"scope_id":"scope_802"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":483.2},{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.664},"qualifying_outcomes":50,"scope":{"scope_id":"scope_802"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":483.2},{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":14.6686},"qualifying_outcomes":35,"scope":{"scope_id":"scope_803"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":513.4}]`
- Evidence source IDs: `["ad-limit_233","case_258","outcome-report_3257","outcome-report_3259","scope_802","scope_803","secondary-report_1618","secondary-report_1619"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_108 at scope_802 for $70.0, Fund ad_108 at scope_803 for $35.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $35.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_260

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_47","allocation_usd":60.0,"scope":{"scope_id":"scope_457"}}]`
- Unallocated: $60.00
- Top decision metrics: `[{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2892},"qualifying_outcomes":36,"scope":{"scope_id":"scope_457"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3097},"spend_usd":190.41},{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_457"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5172},"spend_usd":160.35}]`
- Evidence source IDs: `["ad-limit_98","case_260","outcome-report_2081","scope_457","secondary-report_1080"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $120. Fund ad_47 at scope_457 for $60.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $60.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_261

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_05","allocation_usd":60.0,"scope":{"scope_id":"scope_804"}},{"ad_variant_id":"ad_05","allocation_usd":35.0,"scope":{"scope_id":"scope_805"}}]`
- Unallocated: $25.00
- Top decision metrics: `[{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1271},"qualifying_outcomes":105,"scope":{"scope_id":"scope_804"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.375},"spend_usd":328.35},{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.378},"qualifying_outcomes":75,"scope":{"scope_id":"scope_804"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.4595},"spend_usd":328.35},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.815},"qualifying_outcomes":60,"scope":{"scope_id":"scope_805"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.7345},"spend_usd":348.9}]`
- Evidence source IDs: `["ad-limit_235","case_261","outcome-report_3264","outcome-report_3266","scope_804","scope_805","secondary-report_1621","secondary-report_1622"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_05 at scope_804 for $60.0, Fund ad_05 at scope_805 for $35.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $25.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_263

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_61","allocation_usd":67.0,"scope":{"scope_id":"scope_459"}}]`
- Unallocated: $68.00
- Top decision metrics: `[{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.1555},"qualifying_outcomes":44,"scope":{"scope_id":"scope_459"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.1124},"spend_usd":314.84},{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_459"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.3175},"spend_usd":265.16}]`
- Evidence source IDs: `["ad-limit_99","case_263","outcome-report_2089","scope_459","secondary-report_1083"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $135. Fund ad_61 at scope_459 for $67.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $68.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_264

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_24","allocation_usd":80.0,"scope":{"scope_id":"scope_1400"}},{"ad_variant_id":"ad_25","allocation_usd":60.0,"scope":{"scope_id":"scope_1401"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.602},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1400"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.5977},"spend_usd":336.12},{"ad_variant_id":"ad_25","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.0029},"qualifying_outcomes":42,"scope":{"scope_id":"scope_1401"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.6818},"spend_usd":336.12}]`
- Evidence source IDs: `["ad-limit_525","ad-limit_526","ad-limit_527","ad-limit_528","case_264","outcome-report_5036","outcome-report_5038","scope_1400","scope_1401","secondary-report_2411","secondary-report_2412"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_24 at scope_1400 for $80.0, Fund ad_25 at scope_1401 for $60.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_265

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_33","allocation_usd":75.0,"scope":{"scope_id":"scope_808"}},{"ad_variant_id":"ad_34","allocation_usd":35.0,"scope":{"scope_id":"scope_809"}}]`
- Unallocated: $40.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.081},"qualifying_outcomes":180,"scope":{"scope_id":"scope_808"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5472},"spend_usd":554.58},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4014},"qualifying_outcomes":126,"scope":{"scope_id":"scope_808"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.5106},"spend_usd":554.58},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.9518},"qualifying_outcomes":99,"scope":{"scope_id":"scope_809"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.7586},"spend_usd":589.23}]`
- Evidence source IDs: `["ad-limit_239","case_265","outcome-report_3278","outcome-report_3280","scope_808","scope_809","secondary-report_1627","secondary-report_1628"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_33 at scope_808 for $75.0, Fund ad_34 at scope_809 for $35.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $40.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_266

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_54","allocation_usd":65.0,"scope":{"scope_id":"scope_810"}},{"ad_variant_id":"ad_55","allocation_usd":35.0,"scope":{"scope_id":"scope_811"}}]`
- Unallocated: $30.00
- Top decision metrics: `[{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0223},"qualifying_outcomes":52,"scope":{"scope_id":"scope_810"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.9688},"spend_usd":365.16},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":13.0414},"qualifying_outcomes":28,"scope":{"scope_id":"scope_810"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.5556},"spend_usd":365.16},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":24.25},"qualifying_outcomes":16,"scope":{"scope_id":"scope_811"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.7083},"spend_usd":388.0}]`
- Evidence source IDs: `["ad-limit_240","case_266","outcome-report_3283","outcome-report_3287","scope_810","scope_811","secondary-report_1629","secondary-report_1631"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_54 at scope_810 for $65.0, Fund ad_55 at scope_811 for $35.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $30.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_267

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_46","allocation_usd":120.0,"scope":{"scope_id":"scope_1194"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8753},"qualifying_outcomes":45,"scope":{"scope_id":"scope_1194"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.0},"spend_usd":174.39},{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8753},"qualifying_outcomes":45,"scope":{"scope_id":"scope_1194"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.1224},"spend_usd":174.39}]`
- Evidence source IDs: `["case_267","outcome-report_4451","scope_1194","secondary-report_2167"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_46 at scope_1194 for $120.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_268

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_203","allocation_usd":130.0,"scope":{"scope_id":"scope_1196"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_203","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.2266},"qualifying_outcomes":130,"scope":{"scope_id":"scope_1196"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1633},"spend_usd":419.46},{"ad_variant_id":"ad_202","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.712},"qualifying_outcomes":113,"scope":{"scope_id":"scope_1196"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1967},"spend_usd":419.46}]`
- Evidence source IDs: `["ad-limit_829","ad-limit_832","case_268","outcome-report_4459","outcome-report_5239","scope_1196","secondary-report_2171"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $130. Fund ad_203 at scope_1196 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_270

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_102","allocation_usd":135.0,"scope":{"scope_id":"scope_812"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.9227},"qualifying_outcomes":105,"scope":{"scope_id":"scope_812"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.0847},"spend_usd":936.88},{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":19.12},"qualifying_outcomes":49,"scope":{"scope_id":"scope_812"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5},"spend_usd":936.88}]`
- Evidence source IDs: `["case_270","outcome-report_3290","scope_812","scope_813","secondary-report_1632"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_102 at scope_812 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_272

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":125.0,"scope":{"scope_id":"scope_463"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":416.0},"qualifying_outcomes":416,"scope":{"scope_id":"scope_463"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.8462},"spend_usd":1718.73},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":195.0},"qualifying_outcomes":195,"scope":{"scope_id":"scope_463"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.1667},"spend_usd":1718.73}]`
- Evidence source IDs: `["case_272","outcome-report_2102","outcome-report_2105","scope_463","secondary-report_1088"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_09 at scope_463 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_273

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":125.0,"scope":{"scope_id":"scope_1199"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":7488.0},"qualifying_outcomes":288,"scope":{"scope_id":"scope_1199"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.4444},"spend_usd":2037.12},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":5824.0},"qualifying_outcomes":224,"scope":{"scope_id":"scope_1199"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5217},"spend_usd":2037.12}]`
- Evidence source IDs: `["case_273","outcome-report_4463","scope_1199","secondary-report_2173"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_50 at scope_1199 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_274

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_01","allocation_usd":120.0,"scope":{"scope_id":"scope_1202"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.3019},"qualifying_outcomes":80,"scope":{"scope_id":"scope_1202"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":504.15},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.4025},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1202"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.2308},"spend_usd":504.15}]`
- Evidence source IDs: `["case_274","outcome-report_4472","scope_1202","secondary-report_2176"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_01 at scope_1202 for $120.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_275

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_76","allocation_usd":130.0,"scope":{"scope_id":"scope_257"}}]`
- Unallocated: $25.00
- Top decision metrics: `[{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.3158},"qualifying_outcomes":19,"scope":{"scope_id":"scope_257"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":13.6364},"spend_usd":120.0},{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.0},"qualifying_outcomes":12,"scope":{"scope_id":"scope_257"},"secondary":{"limit":18.0,"meets_limit":false,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":33.3333},"spend_usd":120.0}]`
- Evidence source IDs: `["case_275","outcome-report_1496","scope_257","secondary-report_817"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_76 at scope_257 for $130.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $25.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_276

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_46","allocation_usd":120.0,"scope":{"scope_id":"scope_1204"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4507},"qualifying_outcomes":90,"scope":{"scope_id":"scope_1204"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.0},"spend_usd":400.56},{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4507},"qualifying_outcomes":90,"scope":{"scope_id":"scope_1204"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.1224},"spend_usd":400.56}]`
- Evidence source IDs: `["case_276","outcome-report_4480","scope_1204","secondary-report_2179"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_46 at scope_1204 for $120.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_277

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_139","allocation_usd":130.0,"scope":{"scope_id":"scope_1207"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5094},"qualifying_outcomes":96,"scope":{"scope_id":"scope_1207"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.5263},"spend_usd":432.9},{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0125},"qualifying_outcomes":72,"scope":{"scope_id":"scope_1207"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.375},"spend_usd":432.9}]`
- Evidence source IDs: `["case_277","outcome-report_4486","scope_1207","secondary-report_2182"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_139 at scope_1207 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_281

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_136","allocation_usd":62.0,"scope":{"scope_id":"scope_469"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.8827},"qualifying_outcomes":44,"scope":{"scope_id":"scope_469"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.4651},"spend_usd":522.84},{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_469"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.1562},"spend_usd":440.28}]`
- Evidence source IDs: `["ad-limit_100","case_281","outcome-report_2123","scope_469","secondary-report_1098"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $125. Fund ad_136 at scope_469 for $62.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_282

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_33","allocation_usd":150.0,"scope":{"scope_id":"scope_471"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":196,"scope":{"scope_id":"scope_471"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6271},"spend_usd":904.12},{"ad_variant_id":"ad_34","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":154,"scope":{"scope_id":"scope_471"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2464},"spend_usd":904.12}]`
- Evidence source IDs: `["ad-limit_746","case_282","outcome-report_2130","scope_471","secondary-report_1100"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_33 at scope_471 for $150.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_283

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_41","allocation_usd":160.0,"scope":{"scope_id":"scope_1210"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_41","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.92},"qualifying_outcomes":195,"scope":{"scope_id":"scope_1210"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":1349.4},{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.4364},"qualifying_outcomes":143,"scope":{"scope_id":"scope_1210"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9365},"spend_usd":1349.4}]`
- Evidence source IDs: `["case_283","outcome-report_4494","scope_1210","secondary-report_2185"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_41 at scope_1210 for $160.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_285

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":155.0,"scope":{"scope_id":"scope_1213"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":7980.0},"qualifying_outcomes":190,"scope":{"scope_id":"scope_1213"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.5455},"spend_usd":817.8},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":6300.0},"qualifying_outcomes":150,"scope":{"scope_id":"scope_1213"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.3492},"spend_usd":817.8}]`
- Evidence source IDs: `["case_285","outcome-report_4503","scope_1213","secondary-report_2188"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_123 at scope_1213 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_287

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_72","allocation_usd":150.0,"scope":{"scope_id":"scope_1216"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5187},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1216"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5},"spend_usd":331.12},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.5255},"qualifying_outcomes":44,"scope":{"scope_id":"scope_1217"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":331.12}]`
- Evidence source IDs: `["case_287","outcome-report_4511","scope_1216","scope_1217","secondary-report_2191"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_72 at scope_1216 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_288

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_28","allocation_usd":145.0,"scope":{"scope_id":"scope_1220"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3952},"qualifying_outcomes":105,"scope":{"scope_id":"scope_1220"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":566.5},{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.6647},"qualifying_outcomes":85,"scope":{"scope_id":"scope_1220"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":566.5}]`
- Evidence source IDs: `["case_288","outcome-report_4520","scope_1220","secondary-report_2194"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_28 at scope_1220 for $145.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_289

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_136","allocation_usd":125.0,"scope":{"scope_id":"scope_822"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1088},"qualifying_outcomes":96,"scope":{"scope_id":"scope_822"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.4118},"spend_usd":298.44},{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.7827},"qualifying_outcomes":44,"scope":{"scope_id":"scope_822"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8361},"spend_usd":298.44}]`
- Evidence source IDs: `["case_289","outcome-report_3323","scope_821","scope_822","secondary-report_1648"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_136 at scope_822 for $125.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_290

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_128","allocation_usd":80.0,"scope":{"scope_id":"scope_825"}}]`
- Unallocated: $80.00
- Top decision metrics: `[{"ad_variant_id":"ad_128","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.2067},"qualifying_outcomes":162,"scope":{"scope_id":"scope_825"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5862},"spend_usd":1167.48}]`
- Evidence source IDs: `["ad-limit_255","case_290","outcome-report_3331","scope_824","scope_825","secondary-report_1652"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_128 at scope_825 for $80.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $80.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_291

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_127","allocation_usd":160.0,"scope":{"scope_id":"scope_475"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_127","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":308,"scope":{"scope_id":"scope_475"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":1059.52},{"ad_variant_id":"ad_128","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":242,"scope":{"scope_id":"scope_475"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4627},"spend_usd":1059.52}]`
- Evidence source IDs: `["ad-limit_761","case_291","outcome-report_2143","scope_475","secondary-report_1106"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_127 at scope_475 for $160.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_293

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_13","allocation_usd":62.0,"scope":{"scope_id":"scope_291"}},{"ad_variant_id":"ad_12","allocation_usd":58.0,"scope":{"scope_id":"scope_292"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_13","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":23.0},"qualifying_outcomes":23,"scope":{"scope_id":"scope_291"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":105.0},{"ad_variant_id":"ad_12","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":18.0},"qualifying_outcomes":18,"scope":{"scope_id":"scope_292"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":105.0},{"ad_variant_id":"ad_12","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":30.0},"qualifying_outcomes":30,"scope":{"scope_id":"scope_291"},"secondary":{"limit":10.0,"meets_limit":false,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":12.069},"spend_usd":105.0}]`
- Evidence source IDs: `["ad-limit_15","ad-limit_16","case_293","outcome-report_1511","outcome-report_1513","scope_291","scope_292","secondary-report_825","secondary-report_826"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_13 at scope_291 for $62.0, Fund ad_12 at scope_292 for $58.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_294

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_152","allocation_usd":145.0,"scope":{"scope_id":"scope_150"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_152","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8367},"qualifying_outcomes":162,"scope":{"scope_id":"scope_150"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.6614},"spend_usd":621.54},{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.9685},"qualifying_outcomes":78,"scope":{"scope_id":"scope_150"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.5714},"spend_usd":621.54}]`
- Evidence source IDs: `["case_294","outcome-report_1174","scope_150","secondary-report_649"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $145. Fund ad_152 at scope_150 for $145.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_295

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_01","allocation_usd":120.0,"scope":{"scope_id":"scope_828"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7076},"qualifying_outcomes":119,"scope":{"scope_id":"scope_828"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.2437},"spend_usd":441.21},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0033},"qualifying_outcomes":63,"scope":{"scope_id":"scope_828"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.589},"spend_usd":441.21}]`
- Evidence source IDs: `["case_295","outcome-report_3337","scope_828","secondary-report_1655"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_01 at scope_828 for $120.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_296

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_124","allocation_usd":155.0,"scope":{"scope_id":"scope_1402"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4800.0},"qualifying_outcomes":192,"scope":{"scope_id":"scope_1402"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.1667},"spend_usd":1090.08},{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4320.0},"qualifying_outcomes":240,"scope":{"scope_id":"scope_1402"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.1282},"spend_usd":1090.08}]`
- Evidence source IDs: `["case_296","outcome-report_5042","scope_1402","secondary-report_2414"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_124 at scope_1402 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_297

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_127","allocation_usd":160.0,"scope":{"scope_id":"scope_831"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_127","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.2782},"qualifying_outcomes":238,"scope":{"scope_id":"scope_831"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.209},"spend_usd":1494.22},{"ad_variant_id":"ad_128","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.8589},"qualifying_outcomes":126,"scope":{"scope_id":"scope_831"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":1494.22}]`
- Evidence source IDs: `["case_297","outcome-report_3349","scope_831","scope_832","secondary-report_1661"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_127 at scope_831 for $160.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_298

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_34","allocation_usd":75.0,"scope":{"scope_id":"scope_477"}}]`
- Unallocated: $75.00
- Top decision metrics: `[{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.8969},"qualifying_outcomes":13,"scope":{"scope_id":"scope_477"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":115.66},{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_477"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":115.66}]`
- Evidence source IDs: `["ad-limit_101","case_298","outcome-report_2151","scope_477","secondary-report_1110"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_34 at scope_477 for $75.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $75.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_299

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_135","allocation_usd":125.0,"scope":{"scope_id":"scope_478"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4691},"qualifying_outcomes":154,"scope":{"scope_id":"scope_478"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":12.0},"spend_usd":688.24},{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.7835},"qualifying_outcomes":119,"scope":{"scope_id":"scope_478"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":688.24}]`
- Evidence source IDs: `["case_299","outcome-report_2155","scope_478","secondary-report_1111"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_135 at scope_478 for $125.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_300

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_107","allocation_usd":140.0,"scope":{"scope_id":"scope_1223"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3544},"qualifying_outcomes":108,"scope":{"scope_id":"scope_1223"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":470.28},{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5986},"qualifying_outcomes":84,"scope":{"scope_id":"scope_1223"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":470.28}]`
- Evidence source IDs: `["case_300","outcome-report_4529","scope_1223","secondary-report_2197"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_107 at scope_1223 for $140.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_302

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_117","allocation_usd":150.0,"scope":{"scope_id":"scope_229"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.6675},"qualifying_outcomes":84,"scope":{"scope_id":"scope_229"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.322},"spend_usd":896.07},{"ad_variant_id":"ad_181","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0957},"qualifying_outcomes":147,"scope":{"scope_id":"scope_229"},"secondary":{"limit":10.0,"meets_limit":null,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"unavailable","unit":"percent","value":null},"spend_usd":896.07}]`
- Evidence source IDs: `["case_302","outcome-report_1412","scope_229","secondary-report_773"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $150. Fund ad_117 at scope_229 for $150.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_303

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_33","allocation_usd":150.0,"scope":{"scope_id":"scope_1225"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4238},"qualifying_outcomes":112,"scope":{"scope_id":"scope_1225"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":495.46},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4238},"qualifying_outcomes":112,"scope":{"scope_id":"scope_1225"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5472},"spend_usd":495.46}]`
- Evidence source IDs: `["ad-limit_667","ad-limit_668","case_303","outcome-report_4538","scope_1225","secondary-report_2200"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_33 at scope_1225 for $150.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_304

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":155.0,"scope":{"scope_id":"scope_1227"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":3528.0},"qualifying_outcomes":84,"scope":{"scope_id":"scope_1227"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.0},"spend_usd":395.22},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":3528.0},"qualifying_outcomes":84,"scope":{"scope_id":"scope_1227"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.8387},"spend_usd":395.22}]`
- Evidence source IDs: `["case_304","outcome-report_4544","scope_1227","secondary-report_2203"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_123 at scope_1227 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_305

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_213","allocation_usd":120.0,"scope":{"scope_id":"scope_1229"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_213","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1037},"qualifying_outcomes":168,"scope":{"scope_id":"scope_1229"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8235},"spend_usd":689.43},{"ad_variant_id":"ad_212","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4479},"qualifying_outcomes":155,"scope":{"scope_id":"scope_1229"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8039},"spend_usd":689.43}]`
- Evidence source IDs: `["ad-limit_887","ad-limit_891","case_305","outcome-report_4550","outcome-report_5258","scope_1229","secondary-report_2206"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $120. Fund ad_213 at scope_1229 for $120.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_306

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_63","allocation_usd":140.0,"scope":{"scope_id":"scope_1232"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.8579},"qualifying_outcomes":266,"scope":{"scope_id":"scope_1232"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.5641},"spend_usd":1292.2},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1533},"qualifying_outcomes":210,"scope":{"scope_id":"scope_1232"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.0833},"spend_usd":1292.2}]`
- Evidence source IDs: `["case_306","outcome-report_4556","scope_1232","secondary-report_2209"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_63 at scope_1232 for $140.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_307

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_41","allocation_usd":75.0,"scope":{"scope_id":"scope_480"}}]`
- Unallocated: $85.00
- Top decision metrics: `[{"ad_variant_id":"ad_41","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":190.0},"qualifying_outcomes":190,"scope":{"scope_id":"scope_480"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6271},"spend_usd":1041.5},{"ad_variant_id":"ad_42","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":130.0},"qualifying_outcomes":130,"scope":{"scope_id":"scope_480"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":1041.5}]`
- Evidence source IDs: `["ad-limit_716","ad-limit_717","case_307","outcome-report_2161","scope_480","secondary-report_1114"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_41 at scope_480 for $75.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $85.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_308

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_131","allocation_usd":112.0,"scope":{"scope_id":"scope_482"}}]`
- Unallocated: $8.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":210.0},"qualifying_outcomes":210,"scope":{"scope_id":"scope_482"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9208},"spend_usd":617.33},{"ad_variant_id":"ad_132","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":98.0},"qualifying_outcomes":98,"scope":{"scope_id":"scope_482"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0423},"spend_usd":617.33}]`
- Evidence source IDs: `["ad-limit_734","ad-limit_735","case_308","outcome-report_2168","outcome-report_2171","scope_482","secondary-report_1117"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_131 at scope_482 for $112.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $8.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_309

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_38","allocation_usd":155.0,"scope":{"scope_id":"scope_484"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.4029},"qualifying_outcomes":196,"scope":{"scope_id":"scope_484"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":1450.96},{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.4547},"qualifying_outcomes":266,"scope":{"scope_id":"scope_484"},"secondary":{"limit":8.0,"meets_limit":false,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0},"spend_usd":1450.96}]`
- Evidence source IDs: `["case_309","outcome-report_2177","scope_484","secondary-report_1121"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_38 at scope_484 for $155.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_311

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_132","allocation_usd":60.0,"scope":{"scope_id":"scope_486"}}]`
- Unallocated: $60.00
- Top decision metrics: `[{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.47},"qualifying_outcomes":10,"scope":{"scope_id":"scope_486"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1395},"spend_usd":104.7},{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_486"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2848},"spend_usd":104.7}]`
- Evidence source IDs: `["ad-limit_102","case_311","outcome-report_2182","scope_486","secondary-report_1124"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_132 at scope_486 for $60.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $60.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_312

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_67","allocation_usd":145.0,"scope":{"scope_id":"scope_838"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7528},"qualifying_outcomes":198,"scope":{"scope_id":"scope_838"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":941.05},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.1292},"qualifying_outcomes":132,"scope":{"scope_id":"scope_839"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.3492},"spend_usd":941.05}]`
- Evidence source IDs: `["ad-limit_268","ad-limit_269","ad-limit_270","case_312","outcome-report_3369","scope_838","scope_839","secondary-report_1671"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_67 at scope_838 for $145.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_313

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_81","allocation_usd":75.0,"scope":{"scope_id":"scope_1403"}},{"ad_variant_id":"ad_82","allocation_usd":85.0,"scope":{"scope_id":"scope_1404"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1039},"qualifying_outcomes":322,"scope":{"scope_id":"scope_1403"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":1321.46},{"ad_variant_id":"ad_82","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8994},"qualifying_outcomes":224,"scope":{"scope_id":"scope_1404"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8947},"spend_usd":1321.46},{"ad_variant_id":"ad_84","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.0448},"qualifying_outcomes":434,"scope":{"scope_id":"scope_1403"},"secondary":{"limit":10.0,"meets_limit":false,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.9533},"spend_usd":1321.46}]`
- Evidence source IDs: `["ad-limit_529","ad-limit_530","ad-limit_531","ad-limit_532","case_313","outcome-report_5044","outcome-report_5046","scope_1403","scope_1404","secondary-report_2415","secondary-report_2416"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $160. Fund ad_81 at scope_1403 for $75.0, Fund ad_82 at scope_1404 for $85.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_314

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_139","allocation_usd":130.0,"scope":{"scope_id":"scope_1235"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5319},"qualifying_outcomes":64,"scope":{"scope_id":"scope_1235"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.5263},"spend_usd":290.04},{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0425},"qualifying_outcomes":48,"scope":{"scope_id":"scope_1235"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.375},"spend_usd":290.04}]`
- Evidence source IDs: `["case_314","outcome-report_4564","scope_1235","secondary-report_2212"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_139 at scope_1235 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_315

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_118","allocation_usd":75.0,"scope":{"scope_id":"scope_487"}}]`
- Unallocated: $75.00
- Top decision metrics: `[{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.256},"qualifying_outcomes":20,"scope":{"scope_id":"scope_487"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":85.12},{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.7382},"qualifying_outcomes":11,"scope":{"scope_id":"scope_487"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":85.12}]`
- Evidence source IDs: `["ad-limit_103","case_315","outcome-report_2187","scope_487","secondary-report_1126"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_118 at scope_487 for $75.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $75.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_316

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_25","allocation_usd":140.0,"scope":{"scope_id":"scope_843"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_25","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.5671},"qualifying_outcomes":105,"scope":{"scope_id":"scope_843"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.0},"spend_usd":269.55},{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.594},"qualifying_outcomes":75,"scope":{"scope_id":"scope_841"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":269.55}]`
- Evidence source IDs: `["case_316","outcome-report_3379","scope_840","scope_841","scope_843","secondary-report_1676"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_25 at scope_843 for $140.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_317

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_151","allocation_usd":145.0,"scope":{"scope_id":"scope_148"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_151","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4033},"qualifying_outcomes":108,"scope":{"scope_id":"scope_148"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.7302},"spend_usd":475.56},{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.1454},"qualifying_outcomes":52,"scope":{"scope_id":"scope_148"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.5714},"spend_usd":475.56}]`
- Evidence source IDs: `["case_317","outcome-report_1168","scope_148","secondary-report_646"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $145. Fund ad_151 at scope_148 for $145.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_318

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_154","allocation_usd":155.0,"scope":{"scope_id":"scope_156"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_154","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8332},"qualifying_outcomes":150,"scope":{"scope_id":"scope_156"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.8966},"spend_usd":574.98},{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.7118},"qualifying_outcomes":66,"scope":{"scope_id":"scope_156"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0175},"spend_usd":574.98}]`
- Evidence source IDs: `["case_318","outcome-report_1192","scope_156","secondary-report_659"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $155. Fund ad_154 at scope_156 for $155.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_319

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_37","allocation_usd":72.0,"scope":{"scope_id":"scope_1405"}},{"ad_variant_id":"ad_38","allocation_usd":83.0,"scope":{"scope_id":"scope_1406"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.1511},"qualifying_outcomes":133,"scope":{"scope_id":"scope_1405"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":1084.09},{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":12.9058},"qualifying_outcomes":84,"scope":{"scope_id":"scope_1406"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5901},"spend_usd":1084.09},{"ad_variant_id":"ad_154","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.7359},"qualifying_outcomes":189,"scope":{"scope_id":"scope_1405"},"secondary":{"limit":8.0,"meets_limit":false,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":13.4021},"spend_usd":1084.09}]`
- Evidence source IDs: `["ad-limit_533","ad-limit_534","ad-limit_535","ad-limit_536","case_319","outcome-report_5050","outcome-report_5052","scope_1405","scope_1406","secondary-report_2418","secondary-report_2419"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $155. Fund ad_37 at scope_1405 for $72.0, Fund ad_38 at scope_1406 for $83.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_320

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_117","allocation_usd":55.0,"scope":{"scope_id":"scope_1407"}},{"ad_variant_id":"ad_118","allocation_usd":85.0,"scope":{"scope_id":"scope_1408"}}]`
- Unallocated: $10.00
- Top decision metrics: `[{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1759},"qualifying_outcomes":110,"scope":{"scope_id":"scope_1407"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.4516},"spend_usd":349.35},{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.658},"qualifying_outcomes":75,"scope":{"scope_id":"scope_1408"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":349.35},{"ad_variant_id":"ad_121","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.329},"qualifying_outcomes":150,"scope":{"scope_id":"scope_1407"},"secondary":{"limit":10.0,"meets_limit":false,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.9425},"spend_usd":349.35}]`
- Evidence source IDs: `["ad-limit_537","ad-limit_538","ad-limit_539","ad-limit_540","case_320","outcome-report_5056","outcome-report_5058","scope_1407","scope_1408","secondary-report_2421","secondary-report_2422"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $150. Fund ad_117 at scope_1407 for $55.0, Fund ad_118 at scope_1408 for $85.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $10.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_322

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_102","allocation_usd":135.0,"scope":{"scope_id":"scope_488"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3381},"qualifying_outcomes":231,"scope":{"scope_id":"scope_488"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":1002.1},{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6938},"qualifying_outcomes":176,"scope":{"scope_id":"scope_488"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":1002.1}]`
- Evidence source IDs: `["case_322","outcome-report_2191","scope_488","secondary-report_1127"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_102 at scope_488 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_323

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_01","allocation_usd":120.0,"scope":{"scope_id":"scope_490"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":1.7751},"qualifying_outcomes":63,"scope":{"scope_id":"scope_490"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.3023},"spend_usd":111.83},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.5782},"qualifying_outcomes":17,"scope":{"scope_id":"scope_490"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.6154},"spend_usd":111.83}]`
- Evidence source IDs: `["case_323","outcome-report_2197","outcome-report_2200","outcome-report_5211","scope_490","secondary-report_1130"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_01 at scope_490 for $120.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_325

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_46","allocation_usd":120.0,"scope":{"scope_id":"scope_1238"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.856},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1238"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.0816},"spend_usd":291.36},{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.07},"qualifying_outcomes":48,"scope":{"scope_id":"scope_1238"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.1224},"spend_usd":291.36}]`
- Evidence source IDs: `["case_325","outcome-report_4573","scope_1238","secondary-report_2215"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_46 at scope_1238 for $120.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_326

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_58","allocation_usd":135.0,"scope":{"scope_id":"scope_1240"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.812},"qualifying_outcomes":45,"scope":{"scope_id":"scope_1240"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.6774},"spend_usd":216.54},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.812},"qualifying_outcomes":45,"scope":{"scope_id":"scope_1240"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1967},"spend_usd":216.54}]`
- Evidence source IDs: `["case_326","outcome-report_4582","scope_1240","secondary-report_2218"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_58 at scope_1240 for $135.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_327

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_86","allocation_usd":60.0,"scope":{"scope_id":"scope_492"}}]`
- Unallocated: $60.00
- Top decision metrics: `[{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.3254},"qualifying_outcomes":13,"scope":{"scope_id":"scope_492"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.2192},"spend_usd":82.23},{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_492"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0796},"spend_usd":82.23}]`
- Evidence source IDs: `["ad-limit_104","case_327","outcome-report_2205","scope_492","secondary-report_1134"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_86 at scope_492 for $60.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $60.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_328

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_117","allocation_usd":70.0,"scope":{"scope_id":"scope_1409"}},{"ad_variant_id":"ad_118","allocation_usd":80.0,"scope":{"scope_id":"scope_1410"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7968},"qualifying_outcomes":198,"scope":{"scope_id":"scope_1409"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.4516},"spend_usd":751.77},{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5687},"qualifying_outcomes":135,"scope":{"scope_id":"scope_1410"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":751.77},{"ad_variant_id":"ad_121","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.7843},"qualifying_outcomes":270,"scope":{"scope_id":"scope_1409"},"secondary":{"limit":10.0,"meets_limit":false,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.9425},"spend_usd":751.77}]`
- Evidence source IDs: `["ad-limit_541","ad-limit_542","ad-limit_543","ad-limit_544","case_328","outcome-report_5062","outcome-report_5064","scope_1409","scope_1410","secondary-report_2424","secondary-report_2425"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $150. Fund ad_117 at scope_1409 for $70.0, Fund ad_118 at scope_1410 for $80.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_329

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_72","allocation_usd":150.0,"scope":{"scope_id":"scope_493"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.798},"qualifying_outcomes":120,"scope":{"scope_id":"scope_493"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":335.76},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9971},"qualifying_outcomes":84,"scope":{"scope_id":"scope_494"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":335.76}]`
- Evidence source IDs: `["case_329","outcome-report_2209","scope_493","scope_494","secondary-report_1135"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_72 at scope_493 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_330

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_21","allocation_usd":67.0,"scope":{"scope_id":"scope_848"}},{"ad_variant_id":"ad_23","allocation_usd":35.0,"scope":{"scope_id":"scope_849"}}]`
- Unallocated: $33.00
- Top decision metrics: `[{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.4679},"qualifying_outcomes":140,"scope":{"scope_id":"scope_848"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.0816},"spend_usd":905.5},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.3187},"qualifying_outcomes":80,"scope":{"scope_id":"scope_848"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.2632},"spend_usd":905.5},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":19.242},"qualifying_outcomes":50,"scope":{"scope_id":"scope_849"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.1224},"spend_usd":962.1}]`
- Evidence source IDs: `["ad-limit_278","case_330","outcome-report_3392","outcome-report_3396","scope_848","scope_849","secondary-report_1682","secondary-report_1684"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_21 at scope_848 for $67.0, Fund ad_23 at scope_849 for $35.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $33.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_331

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_85","allocation_usd":120.0,"scope":{"scope_id":"scope_1243"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2967},"qualifying_outcomes":147,"scope":{"scope_id":"scope_1243"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":778.61},{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.5429},"qualifying_outcomes":119,"scope":{"scope_id":"scope_1243"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.8966},"spend_usd":778.61}]`
- Evidence source IDs: `["case_331","outcome-report_4588","scope_1243","secondary-report_2221"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_85 at scope_1243 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_332

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_46","allocation_usd":70.0,"scope":{"scope_id":"scope_1411"}},{"ad_variant_id":"ad_47","allocation_usd":50.0,"scope":{"scope_id":"scope_1412"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.8346},"qualifying_outcomes":96,"scope":{"scope_id":"scope_1411"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.0303},"spend_usd":464.12},{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.4461},"qualifying_outcomes":72,"scope":{"scope_id":"scope_1412"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.2632},"spend_usd":464.12}]`
- Evidence source IDs: `["ad-limit_545","ad-limit_546","ad-limit_547","ad-limit_548","case_332","outcome-report_5068","outcome-report_5070","scope_1411","scope_1412","secondary-report_2427","secondary-report_2428"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_46 at scope_1411 for $70.0, Fund ad_47 at scope_1412 for $50.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_333

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_72","allocation_usd":85.0,"scope":{"scope_id":"scope_1413"}},{"ad_variant_id":"ad_71","allocation_usd":65.0,"scope":{"scope_id":"scope_1414"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2127},"qualifying_outcomes":130,"scope":{"scope_id":"scope_1413"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":677.65},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.7765},"qualifying_outcomes":100,"scope":{"scope_id":"scope_1414"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":677.65}]`
- Evidence source IDs: `["ad-limit_549","ad-limit_550","ad-limit_551","ad-limit_552","case_333","outcome-report_5072","outcome-report_5074","scope_1413","scope_1414","secondary-report_2429","secondary-report_2430"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_72 at scope_1413 for $85.0, Fund ad_71 at scope_1414 for $65.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_334

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_23","allocation_usd":67.0,"scope":{"scope_id":"scope_850"}},{"ad_variant_id":"ad_23","allocation_usd":35.0,"scope":{"scope_id":"scope_851"}}]`
- Unallocated: $33.00
- Top decision metrics: `[{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1507},"qualifying_outcomes":182,"scope":{"scope_id":"scope_850"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.2632},"spend_usd":1119.43},{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.7637},"qualifying_outcomes":104,"scope":{"scope_id":"scope_850"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.0816},"spend_usd":1119.43},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":18.3},"qualifying_outcomes":65,"scope":{"scope_id":"scope_851"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.1224},"spend_usd":1189.5}]`
- Evidence source IDs: `["ad-limit_281","case_334","outcome-report_3401","outcome-report_3403","scope_850","scope_851","secondary-report_1686","secondary-report_1687"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_23 at scope_850 for $67.0, Fund ad_23 at scope_851 for $35.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $33.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_335

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_34","allocation_usd":75.0,"scope":{"scope_id":"scope_853"}}]`
- Unallocated: $75.00
- Top decision metrics: `[{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.8927},"qualifying_outcomes":77,"scope":{"scope_id":"scope_853"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":530.74}]`
- Evidence source IDs: `["ad-limit_285","case_335","outcome-report_3408","scope_852","scope_853","secondary-report_1689"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_34 at scope_853 for $75.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $75.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_336

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_63","allocation_usd":140.0,"scope":{"scope_id":"scope_1246"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3368},"qualifying_outcomes":171,"scope":{"scope_id":"scope_1246"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.5641},"spend_usd":741.6},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.4933},"qualifying_outcomes":135,"scope":{"scope_id":"scope_1246"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.0833},"spend_usd":741.6}]`
- Evidence source IDs: `["case_336","outcome-report_4597","scope_1246","secondary-report_2224"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_63 at scope_1246 for $140.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_337

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_149","allocation_usd":140.0,"scope":{"scope_id":"scope_144"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_149","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.3681},"qualifying_outcomes":156,"scope":{"scope_id":"scope_144"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2581},"spend_usd":525.42},{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.2975},"qualifying_outcomes":72,"scope":{"scope_id":"scope_144"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4468},"spend_usd":525.42}]`
- Evidence source IDs: `["case_337","outcome-report_1156","scope_144","secondary-report_640"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $140. Fund ad_149 at scope_144 for $140.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_339

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":125.0,"scope":{"scope_id":"scope_498"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":10140.0},"qualifying_outcomes":390,"scope":{"scope_id":"scope_498"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3435},"spend_usd":1368.15},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":7800.0},"qualifying_outcomes":300,"scope":{"scope_id":"scope_498"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3333},"spend_usd":1368.15}]`
- Evidence source IDs: `["case_339","outcome-report_2223","scope_498","secondary-report_1141"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_50 at scope_498 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_340

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_113","allocation_usd":145.0,"scope":{"scope_id":"scope_854"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.9405},"qualifying_outcomes":152,"scope":{"scope_id":"scope_854"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.4516},"spend_usd":902.96},{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.2609},"qualifying_outcomes":88,"scope":{"scope_id":"scope_854"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.619},"spend_usd":902.96}]`
- Evidence source IDs: `["case_340","outcome-report_3410","scope_854","scope_855","secondary-report_1690"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_113 at scope_854 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_342

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_101","allocation_usd":135.0,"scope":{"scope_id":"scope_860"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.6216},"qualifying_outcomes":152,"scope":{"scope_id":"scope_860"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5794},"spend_usd":1006.48},{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":20.9683},"qualifying_outcomes":48,"scope":{"scope_id":"scope_860"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.1724},"spend_usd":1006.48}]`
- Evidence source IDs: `["case_342","outcome-report_3435","scope_859","scope_860","secondary-report_1702"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_101 at scope_860 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_343

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_81","allocation_usd":160.0,"scope":{"scope_id":"scope_500"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_81","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":176,"scope":{"scope_id":"scope_500"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":683.04},{"ad_variant_id":"ad_82","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":128,"scope":{"scope_id":"scope_500"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2289},"spend_usd":683.04}]`
- Evidence source IDs: `["ad-limit_755","case_343","outcome-report_2230","scope_500","secondary-report_1144"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_81 at scope_500 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_346

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_92","allocation_usd":125.0,"scope":{"scope_id":"scope_504"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_92","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":207,"scope":{"scope_id":"scope_504"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":899.19},{"ad_variant_id":"ad_93","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":153,"scope":{"scope_id":"scope_504"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0},"spend_usd":899.19}]`
- Evidence source IDs: `["ad-limit_752","case_346","outcome-report_2244","scope_504","secondary-report_1150"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_92 at scope_504 for $125.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_347

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_155","allocation_usd":155.0,"scope":{"scope_id":"scope_158"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_155","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1728},"qualifying_outcomes":150,"scope":{"scope_id":"scope_158"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.7961},"spend_usd":475.92},{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.2109},"qualifying_outcomes":66,"scope":{"scope_id":"scope_158"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0175},"spend_usd":475.92}]`
- Evidence source IDs: `["case_347","outcome-report_1198","scope_158","secondary-report_662"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $155. Fund ad_155 at scope_158 for $155.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_348

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_34","allocation_usd":75.0,"scope":{"scope_id":"scope_506"}}]`
- Unallocated: $75.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1641},"qualifying_outcomes":22,"scope":{"scope_id":"scope_506"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":135.61},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.4315},"qualifying_outcomes":13,"scope":{"scope_id":"scope_506"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":135.61}]`
- Evidence source IDs: `["ad-limit_105","case_348","outcome-report_2252","scope_506","secondary-report_1154"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_34 at scope_506 for $75.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $75.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_349

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_25","allocation_usd":140.0,"scope":{"scope_id":"scope_507"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_25","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.012},"qualifying_outcomes":90,"scope":{"scope_id":"scope_507"},"secondary":{"limit":80.0,"meets_limit":true,"name":"intended_audience_share_of_delivered_guides","operator":">=","status":"confirmed","unit":"percent","value":80.0},"spend_usd":631.08},{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0086},"qualifying_outcomes":126,"scope":{"scope_id":"scope_507"},"secondary":{"limit":80.0,"meets_limit":false,"name":"intended_audience_share_of_delivered_guides","operator":">=","status":"confirmed","unit":"percent","value":77.5},"spend_usd":631.08}]`
- Evidence source IDs: `["case_349","outcome-report_2258","scope_507","secondary-report_2502"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_25 at scope_507 for $140.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass intended_audience_share_of_delivered_guides >= 80% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_350

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_81","allocation_usd":160.0,"scope":{"scope_id":"scope_1249"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5186},"qualifying_outcomes":273,"scope":{"scope_id":"scope_1249"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":960.57},{"ad_variant_id":"ad_82","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3465},"qualifying_outcomes":221,"scope":{"scope_id":"scope_1249"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9365},"spend_usd":960.57}]`
- Evidence source IDs: `["case_350","outcome-report_4606","scope_1249","secondary-report_2227"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_81 at scope_1249 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_351

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_38","allocation_usd":155.0,"scope":{"scope_id":"scope_865"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9121},"qualifying_outcomes":190,"scope":{"scope_id":"scope_865"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0606},"spend_usd":743.3},{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":12.3883},"qualifying_outcomes":60,"scope":{"scope_id":"scope_865"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.303},"spend_usd":743.3}]`
- Evidence source IDs: `["case_351","outcome-report_3454","scope_865","secondary-report_1711"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_38 at scope_865 for $155.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_352

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $215.00
- Allocations: `[{"ad_variant_id":"ad_28","allocation_usd":69.0,"scope":{"scope_id":"scope_299"}},{"ad_variant_id":"ad_29","allocation_usd":75.0,"scope":{"scope_id":"scope_300"}}]`
- Unallocated: $71.00
- Top decision metrics: `[{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5769},"qualifying_outcomes":26,"scope":{"scope_id":"scope_299"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5472},"spend_usd":93.0},{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4286},"qualifying_outcomes":21,"scope":{"scope_id":"scope_300"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8431},"spend_usd":93.0},{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.8182},"qualifying_outcomes":33,"scope":{"scope_id":"scope_299"},"secondary":{"limit":10.0,"meets_limit":false,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":13.1148},"spend_usd":93.0}]`
- Evidence source IDs: `["ad-limit_27","ad-limit_28","case_352","outcome-report_1535","outcome-report_1537","scope_299","scope_300","secondary-report_837","secondary-report_838"]`
- Comparison statuses: `[]`
- Rationale: Budget $215. Fund ad_28 at scope_299 for $69.0, Fund ad_29 at scope_300 for $75.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $71.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_353

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_107","allocation_usd":70.0,"scope":{"scope_id":"scope_867"}},{"ad_variant_id":"ad_108","allocation_usd":35.0,"scope":{"scope_id":"scope_868"}}]`
- Unallocated: $35.00
- Top decision metrics: `[{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.3556},"qualifying_outcomes":48,"scope":{"scope_id":"scope_867"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":305.07},{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.169},"qualifying_outcomes":30,"scope":{"scope_id":"scope_867"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":305.07},{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":15.4343},"qualifying_outcomes":21,"scope":{"scope_id":"scope_868"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":324.12}]`
- Evidence source IDs: `["ad-limit_290","case_353","outcome-report_3460","outcome-report_3464","scope_867","scope_868","secondary-report_1714","secondary-report_1716"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_107 at scope_867 for $70.0, Fund ad_108 at scope_868 for $35.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $35.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_354

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_54","allocation_usd":130.0,"scope":{"scope_id":"scope_1252"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.93},"qualifying_outcomes":80,"scope":{"scope_id":"scope_1252"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":18.4211},"spend_usd":394.4},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1625},"qualifying_outcomes":64,"scope":{"scope_id":"scope_1252"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.6863},"spend_usd":394.4}]`
- Evidence source IDs: `["case_354","outcome-report_4614","scope_1252","secondary-report_2230"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_54 at scope_1252 for $130.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_355

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_187","allocation_usd":130.0,"scope":{"scope_id":"scope_248"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_187","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5488},"qualifying_outcomes":120,"scope":{"scope_id":"scope_248"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.4575},"spend_usd":425.85},{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.5515},"qualifying_outcomes":65,"scope":{"scope_id":"scope_248"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.8696},"spend_usd":425.85}]`
- Evidence source IDs: `["case_355","outcome-report_1472","outcome-report_1474","scope_248","secondary-report_806","secondary-report_807"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $130. Fund ad_187 at scope_248 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_358

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_140","allocation_usd":130.0,"scope":{"scope_id":"scope_509"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5111},"qualifying_outcomes":90,"scope":{"scope_id":"scope_509"},"secondary":{"limit":82.0,"meets_limit":true,"name":"correct_practice_org_share_of_workflow_starts","operator":">=","status":"confirmed","unit":"percent","value":84.4444},"spend_usd":496.0},{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1333},"qualifying_outcomes":120,"scope":{"scope_id":"scope_509"},"secondary":{"limit":82.0,"meets_limit":false,"name":"correct_practice_org_share_of_workflow_starts","operator":">=","status":"confirmed","unit":"percent","value":78.1609},"spend_usd":496.0}]`
- Evidence source IDs: `["case_358","outcome-report_2265","scope_509","secondary-report_2521"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_140 at scope_509 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass correct_practice_org_share_of_workflow_starts >= 82% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_359

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_117","allocation_usd":150.0,"scope":{"scope_id":"scope_1255"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.722},"qualifying_outcomes":165,"scope":{"scope_id":"scope_1255"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":779.13},{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.4391},"qualifying_outcomes":121,"scope":{"scope_id":"scope_1255"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":779.13}]`
- Evidence source IDs: `["case_359","outcome-report_4622","scope_1255","secondary-report_2233"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_117 at scope_1255 for $150.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_360

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_68","allocation_usd":145.0,"scope":{"scope_id":"scope_511"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1853},"qualifying_outcomes":247,"scope":{"scope_id":"scope_511"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":786.76},{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.5217},"qualifying_outcomes":312,"scope":{"scope_id":"scope_511"},"secondary":{"limit":8.0,"meets_limit":false,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0},"spend_usd":786.76}]`
- Evidence source IDs: `["case_360","outcome-report_2272","scope_511","secondary-report_1162"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_68 at scope_511 for $145.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_361

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_85","allocation_usd":120.0,"scope":{"scope_id":"scope_513"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7894},"qualifying_outcomes":187,"scope":{"scope_id":"scope_513"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":708.62},{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3683},"qualifying_outcomes":132,"scope":{"scope_id":"scope_513"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":708.62}]`
- Evidence source IDs: `["case_361","outcome-report_2276","scope_513","secondary-report_1164"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_85 at scope_513 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_362

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_37","allocation_usd":155.0,"scope":{"scope_id":"scope_874"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.7007},"qualifying_outcomes":120,"scope":{"scope_id":"scope_874"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.6738},"spend_usd":684.08},{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":12.2157},"qualifying_outcomes":56,"scope":{"scope_id":"scope_874"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.1282},"spend_usd":684.08}]`
- Evidence source IDs: `["case_362","outcome-report_3483","scope_874","secondary-report_1725"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_37 at scope_874 for $155.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_364

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":155.0,"scope":{"scope_id":"scope_1258"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":11172.0},"qualifying_outcomes":266,"scope":{"scope_id":"scope_1258"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.5455},"spend_usd":1148.28},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":8820.0},"qualifying_outcomes":210,"scope":{"scope_id":"scope_1258"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.3492},"spend_usd":1148.28}]`
- Evidence source IDs: `["case_364","outcome-report_4631","scope_1258","secondary-report_2236"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_123 at scope_1258 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_365

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_127","allocation_usd":160.0,"scope":{"scope_id":"scope_877"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_127","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7904},"qualifying_outcomes":336,"scope":{"scope_id":"scope_877"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.383},"spend_usd":1609.58},{"ad_variant_id":"ad_128","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.3872},"qualifying_outcomes":252,"scope":{"scope_id":"scope_878"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5862},"spend_usd":1609.58}]`
- Evidence source IDs: `["ad-limit_296","ad-limit_297","ad-limit_298","case_365","outcome-report_3495","scope_877","scope_878","secondary-report_1731"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_127 at scope_877 for $160.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_366

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_29","allocation_usd":72.0,"scope":{"scope_id":"scope_517"}}]`
- Unallocated: $73.00
- Top decision metrics: `[{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.2633},"qualifying_outcomes":60,"scope":{"scope_id":"scope_517"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5472},"spend_usd":615.8},{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_517"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.874},"spend_usd":518.6}]`
- Evidence source IDs: `["ad-limit_106","case_366","outcome-report_2290","scope_517","secondary-report_1171"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $145. Fund ad_29 at scope_517 for $72.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $73.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_367

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_12","allocation_usd":65.0,"scope":{"scope_id":"scope_880"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_12","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.1638},"qualifying_outcomes":91,"scope":{"scope_id":"scope_880"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.4516},"spend_usd":742.91}]`
- Evidence source IDs: `["ad-limit_303","case_367","outcome-report_3501","scope_879","scope_880","secondary-report_1734"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_12 at scope_880 for $65.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_370

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_42","allocation_usd":80.0,"scope":{"scope_id":"scope_884"}}]`
- Unallocated: $80.00
- Top decision metrics: `[{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6653},"qualifying_outcomes":120,"scope":{"scope_id":"scope_884"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.878},"spend_usd":679.84}]`
- Evidence source IDs: `["ad-limit_311","case_370","outcome-report_3509","scope_883","scope_884","secondary-report_1738"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_42 at scope_884 for $80.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $80.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_371

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_75","allocation_usd":155.0,"scope":{"scope_id":"scope_1261"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0073},"qualifying_outcomes":120,"scope":{"scope_id":"scope_1261"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.2857},"spend_usd":600.88},{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.8282},"qualifying_outcomes":88,"scope":{"scope_id":"scope_1261"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.0625},"spend_usd":600.88}]`
- Evidence source IDs: `["case_371","outcome-report_4640","scope_1261","secondary-report_2239"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_75 at scope_1261 for $155.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_372

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_118","allocation_usd":150.0,"scope":{"scope_id":"scope_886"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.6879},"qualifying_outcomes":209,"scope":{"scope_id":"scope_886"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":979.77},{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":14.845},"qualifying_outcomes":66,"scope":{"scope_id":"scope_886"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1081},"spend_usd":979.77}]`
- Evidence source IDs: `["case_372","outcome-report_3517","scope_886","secondary-report_1742"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_118 at scope_886 for $150.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_374

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $207.00
- Allocations: `[{"ad_variant_id":"ad_33","allocation_usd":88.0,"scope":{"scope_id":"scope_305"}},{"ad_variant_id":"ad_34","allocation_usd":82.0,"scope":{"scope_id":"scope_306"}}]`
- Unallocated: $37.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0},"qualifying_outcomes":20,"scope":{"scope_id":"scope_305"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.383},"spend_usd":100.0},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.1429},"qualifying_outcomes":14,"scope":{"scope_id":"scope_306"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.8182},"spend_usd":100.0},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7037},"qualifying_outcomes":27,"scope":{"scope_id":"scope_305"},"secondary":{"limit":10.0,"meets_limit":false,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":12.7273},"spend_usd":100.0}]`
- Evidence source IDs: `["ad-limit_36","ad-limit_37","case_374","outcome-report_1553","outcome-report_1555","scope_305","scope_306","secondary-report_846","secondary-report_847"]`
- Comparison statuses: `[]`
- Rationale: Budget $207. Fund ad_33 at scope_305 for $88.0, Fund ad_34 at scope_306 for $82.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $37.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_375

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_113","allocation_usd":82.0,"scope":{"scope_id":"scope_1415"}},{"ad_variant_id":"ad_114","allocation_usd":63.0,"scope":{"scope_id":"scope_1416"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.5118},"qualifying_outcomes":102,"scope":{"scope_id":"scope_1415"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":664.2},{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.0636},"qualifying_outcomes":66,"scope":{"scope_id":"scope_1416"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4468},"spend_usd":664.2}]`
- Evidence source IDs: `["ad-limit_553","ad-limit_554","ad-limit_555","ad-limit_556","case_375","outcome-report_5076","outcome-report_5078","scope_1415","scope_1416","secondary-report_2431","secondary-report_2432"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_113 at scope_1415 for $82.0, Fund ad_114 at scope_1416 for $63.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_376

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_205","allocation_usd":140.0,"scope":{"scope_id":"scope_1263"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_205","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.417},"qualifying_outcomes":106,"scope":{"scope_id":"scope_1263"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":362.2},{"ad_variant_id":"ad_204","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8532},"qualifying_outcomes":94,"scope":{"scope_id":"scope_1263"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":362.2}]`
- Evidence source IDs: `["ad-limit_839","ad-limit_843","case_376","outcome-report_4649","outcome-report_5242","scope_1263","secondary-report_2242"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $140. Fund ad_205 at scope_1263 for $140.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_377

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_13","allocation_usd":130.0,"scope":{"scope_id":"scope_1266"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_13","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.421},"qualifying_outcomes":320,"scope":{"scope_id":"scope_1266"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5217},"spend_usd":1414.72},{"ad_variant_id":"ad_12","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5263},"qualifying_outcomes":256,"scope":{"scope_id":"scope_1266"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":1414.72}]`
- Evidence source IDs: `["case_377","outcome-report_4655","scope_1266","secondary-report_2245"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_13 at scope_1266 for $130.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_378

- Router: `creative_test_only` — Question asks for creative analysis or a future test rather than standard spend only.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_175","allocation_usd":135.0,"scope":{"scope_id":"scope_215"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_175","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.933},"qualifying_outcomes":162,"scope":{"scope_id":"scope_215"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":637.14},{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.1685},"qualifying_outcomes":78,"scope":{"scope_id":"scope_215"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6038},"spend_usd":637.14}]`
- Evidence source IDs: `["case_378","outcome-report_1372","scope_215","secondary-report_753"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $135. Fund ad_175 at scope_215 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for creative analysis or a future test rather than standard spend only.

## case_379

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_207","allocation_usd":125.0,"scope":{"scope_id":"scope_1268"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_207","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5019},"qualifying_outcomes":86,"scope":{"scope_id":"scope_1268"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.6957},"spend_usd":473.16},{"ad_variant_id":"ad_206","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.3088},"qualifying_outcomes":75,"scope":{"scope_id":"scope_1268"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.9552},"spend_usd":473.16}]`
- Evidence source IDs: `["ad-limit_859","ad-limit_862","case_379","outcome-report_4666","outcome-report_5249","scope_1268","secondary-report_2249"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $125. Fund ad_207 at scope_1268 for $125.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_380

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_21","allocation_usd":135.0,"scope":{"scope_id":"scope_521"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.9604},"qualifying_outcomes":182,"scope":{"scope_id":"scope_521"},"secondary":{"limit":85.0,"meets_limit":true,"name":"approved_poster_share_of_qr_entries","operator":">=","status":"confirmed","unit":"percent","value":88.3333},"spend_usd":538.79},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.4142},"qualifying_outcomes":84,"scope":{"scope_id":"scope_521"},"secondary":{"limit":85.0,"meets_limit":true,"name":"approved_poster_share_of_qr_entries","operator":">=","status":"confirmed","unit":"percent","value":89.1667},"spend_usd":538.79}]`
- Evidence source IDs: `["case_380","outcome-report_2303","outcome-report_2306","scope_521","secondary-report_2513"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_21 at scope_521 for $135.0. Plans use settled confirmed_eligible_gift_claim evidence and pass approved_poster_share_of_qr_entries >= 85% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_382

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_107","allocation_usd":140.0,"scope":{"scope_id":"scope_525"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.5081},"qualifying_outcomes":252,"scope":{"scope_id":"scope_525"},"secondary":{"limit":95.0,"meets_limit":true,"name":"first_attempt_assigned_test_link_share","operator":">=","status":"confirmed","unit":"percent","value":95.0},"spend_usd":632.03},{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3112},"qualifying_outcomes":119,"scope":{"scope_id":"scope_525"},"secondary":{"limit":95.0,"meets_limit":false,"name":"first_attempt_assigned_test_link_share","operator":">=","status":"confirmed","unit":"percent","value":91.0},"spend_usd":632.03}]`
- Evidence source IDs: `["case_382","outcome-report_2317","outcome-report_2320","scope_525","secondary-report_2522"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_107 at scope_525 for $140.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass first_attempt_assigned_test_link_share >= 95% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_383

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_85","allocation_usd":70.0,"scope":{"scope_id":"scope_1417"}},{"ad_variant_id":"ad_86","allocation_usd":50.0,"scope":{"scope_id":"scope_1418"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.1152},"qualifying_outcomes":216,"scope":{"scope_id":"scope_1417"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9681},"spend_usd":456.88},{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.7195},"qualifying_outcomes":168,"scope":{"scope_id":"scope_1418"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.7922},"spend_usd":456.88}]`
- Evidence source IDs: `["ad-limit_557","ad-limit_558","ad-limit_559","ad-limit_560","case_383","outcome-report_5080","outcome-report_5082","scope_1417","scope_1418","secondary-report_2433","secondary-report_2434"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_85 at scope_1417 for $70.0, Fund ad_86 at scope_1418 for $50.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_384

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_92","allocation_usd":125.0,"scope":{"scope_id":"scope_1271"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_92","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7187},"qualifying_outcomes":225,"scope":{"scope_id":"scope_1271"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":1061.7},{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.4345},"qualifying_outcomes":165,"scope":{"scope_id":"scope_1271"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.3529},"spend_usd":1061.7}]`
- Evidence source IDs: `["case_384","outcome-report_4670","scope_1271","secondary-report_2251"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_92 at scope_1271 for $125.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_385

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_98","allocation_usd":65.0,"scope":{"scope_id":"scope_891"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.9753},"qualifying_outcomes":180,"scope":{"scope_id":"scope_891"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.4516},"spend_usd":1435.56}]`
- Evidence source IDs: `["ad-limit_317","case_385","outcome-report_3532","scope_890","scope_891","secondary-report_1749"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_98 at scope_891 for $65.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_386

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_107","allocation_usd":80.0,"scope":{"scope_id":"scope_1419"}},{"ad_variant_id":"ad_108","allocation_usd":60.0,"scope":{"scope_id":"scope_1420"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.4724},"qualifying_outcomes":125,"scope":{"scope_id":"scope_1419"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":434.05},{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5689},"qualifying_outcomes":95,"scope":{"scope_id":"scope_1420"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":434.05}]`
- Evidence source IDs: `["ad-limit_561","ad-limit_562","ad-limit_563","ad-limit_564","case_386","outcome-report_5084","outcome-report_5086","scope_1419","scope_1420","secondary-report_2435","secondary-report_2436"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_107 at scope_1419 for $80.0, Fund ad_108 at scope_1420 for $60.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_387

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_81","allocation_usd":160.0,"scope":{"scope_id":"scope_892"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5668},"qualifying_outcomes":152,"scope":{"scope_id":"scope_892"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2727},"spend_usd":694.16},{"ad_variant_id":"ad_82","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.8882},"qualifying_outcomes":88,"scope":{"scope_id":"scope_892"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9365},"spend_usd":694.16}]`
- Evidence source IDs: `["case_387","outcome-report_3534","scope_892","secondary-report_1750"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_81 at scope_892 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_388

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_216","allocation_usd":120.0,"scope":{"scope_id":"scope_1273"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_216","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.4831},"qualifying_outcomes":205,"scope":{"scope_id":"scope_1273"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4627},"spend_usd":509.04},{"ad_variant_id":"ad_217","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.8124},"qualifying_outcomes":181,"scope":{"scope_id":"scope_1273"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8125},"spend_usd":509.04}]`
- Evidence source IDs: `["ad-limit_911","ad-limit_915","case_388","outcome-report_4679","outcome-report_5266","scope_1273","secondary-report_2254"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $120. Fund ad_216 at scope_1273 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_389

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_54","allocation_usd":130.0,"scope":{"scope_id":"scope_527"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":1.5648},"qualifying_outcomes":120,"scope":{"scope_id":"scope_527"},"secondary":{"limit":75.0,"meets_limit":true,"name":"target_company_share_of_booked_demos","operator":">=","status":"confirmed","unit":"percent","value":75.0},"spend_usd":187.77},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.2942},"qualifying_outcomes":57,"scope":{"scope_id":"scope_527"},"secondary":{"limit":75.0,"meets_limit":false,"name":"target_company_share_of_booked_demos","operator":">=","status":"confirmed","unit":"percent","value":72.0},"spend_usd":187.77}]`
- Evidence source IDs: `["case_389","outcome-report_2324","outcome-report_2327","scope_527","secondary-report_2509"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_54 at scope_527 for $130.0. Plans use settled attended_qualified_token_spend_demo evidence and pass target_company_share_of_booked_demos >= 75% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_390

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_118","allocation_usd":75.0,"scope":{"scope_id":"scope_529"}}]`
- Unallocated: $75.00
- Top decision metrics: `[{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.4645},"qualifying_outcomes":11,"scope":{"scope_id":"scope_529"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":82.11},{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_529"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":82.11}]`
- Evidence source IDs: `["ad-limit_107","case_390","outcome-report_2332","scope_529","secondary-report_1189"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_118 at scope_529 for $75.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $75.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_391

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_220","allocation_usd":160.0,"scope":{"scope_id":"scope_1275"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_220","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.5347},"qualifying_outcomes":262,"scope":{"scope_id":"scope_1275"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":664.08},{"ad_variant_id":"ad_221","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.8379},"qualifying_outcomes":234,"scope":{"scope_id":"scope_1275"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.383},"spend_usd":664.08}]`
- Evidence source IDs: `["ad-limit_937","ad-limit_940","case_391","outcome-report_4687","outcome-report_5275","scope_1275","secondary-report_2258"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $160. Fund ad_220 at scope_1275 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_392

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_24","allocation_usd":80.0,"scope":{"scope_id":"scope_1421"}},{"ad_variant_id":"ad_25","allocation_usd":60.0,"scope":{"scope_id":"scope_1422"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.695},"qualifying_outcomes":140,"scope":{"scope_id":"scope_1421"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.5977},"spend_usd":797.3},{"ad_variant_id":"ad_25","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.1357},"qualifying_outcomes":98,"scope":{"scope_id":"scope_1422"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.6818},"spend_usd":797.3}]`
- Evidence source IDs: `["ad-limit_565","ad-limit_566","ad-limit_567","ad-limit_568","case_392","outcome-report_5088","outcome-report_5090","scope_1421","scope_1422","secondary-report_2437","secondary-report_2438"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_24 at scope_1421 for $80.0, Fund ad_25 at scope_1422 for $60.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_393

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_144","allocation_usd":120.0,"scope":{"scope_id":"scope_129"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_144","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5727},"qualifying_outcomes":130,"scope":{"scope_id":"scope_129"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.8911},"spend_usd":464.45},{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.7408},"qualifying_outcomes":60,"scope":{"scope_id":"scope_129"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.7143},"spend_usd":464.45}]`
- Evidence source IDs: `["case_393","outcome-report_1110","scope_129","secondary-report_616"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $120. Fund ad_144 at scope_129 for $120.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_394

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_193","allocation_usd":130.0,"scope":{"scope_id":"scope_896"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_193","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5649},"qualifying_outcomes":130,"scope":{"scope_id":"scope_896"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5421},"spend_usd":593.44},{"ad_variant_id":"ad_192","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.7271},"qualifying_outcomes":68,"scope":{"scope_id":"scope_896"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.1282},"spend_usd":593.44}]`
- Evidence source IDs: `["ad-limit_775","ad-limit_778","case_394","outcome-report_3552","outcome-report_5221","scope_896","secondary-report_1759"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $130. Fund ad_193 at scope_896 for $130.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_395

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_86","allocation_usd":120.0,"scope":{"scope_id":"scope_530"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2983},"qualifying_outcomes":156,"scope":{"scope_id":"scope_530"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":826.54},{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.74},"qualifying_outcomes":221,"scope":{"scope_id":"scope_530"},"secondary":{"limit":10.0,"meets_limit":false,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":11.0},"spend_usd":826.54}]`
- Evidence source IDs: `["case_395","outcome-report_2338","scope_530","secondary-report_1191"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_86 at scope_530 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_396

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_46","allocation_usd":60.0,"scope":{"scope_id":"scope_898"}},{"ad_variant_id":"ad_47","allocation_usd":35.0,"scope":{"scope_id":"scope_899"}}]`
- Unallocated: $25.00
- Top decision metrics: `[{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5968},"qualifying_outcomes":133,"scope":{"scope_id":"scope_898"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0606},"spend_usd":478.38},{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2569},"qualifying_outcomes":91,"scope":{"scope_id":"scope_898"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8394},"spend_usd":478.38},{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.261},"qualifying_outcomes":70,"scope":{"scope_id":"scope_899"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.8387},"spend_usd":508.27}]`
- Evidence source IDs: `["ad-limit_318","case_396","outcome-report_3558","outcome-report_3562","scope_898","scope_899","secondary-report_1762","secondary-report_1764"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_46 at scope_898 for $60.0, Fund ad_47 at scope_899 for $35.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $25.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_397

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_208","allocation_usd":160.0,"scope":{"scope_id":"scope_1277"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_208","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8419},"qualifying_outcomes":206,"scope":{"scope_id":"scope_1277"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5217},"spend_usd":791.44},{"ad_variant_id":"ad_209","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3969},"qualifying_outcomes":180,"scope":{"scope_id":"scope_1277"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":791.44}]`
- Evidence source IDs: `["ad-limit_869","ad-limit_873","case_397","outcome-report_4691","outcome-report_5252","scope_1277","secondary-report_2260"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $160. Fund ad_208 at scope_1277 for $160.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_398

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_135","allocation_usd":125.0,"scope":{"scope_id":"scope_900"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.0632},"qualifying_outcomes":110,"scope":{"scope_id":"scope_900"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.7222},"spend_usd":446.95},{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5869},"qualifying_outcomes":80,"scope":{"scope_id":"scope_901"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.3448},"spend_usd":446.95}]`
- Evidence source IDs: `["ad-limit_320","ad-limit_321","ad-limit_322","case_398","outcome-report_3565","scope_900","scope_901","secondary-report_1765"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_135 at scope_900 for $125.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_399

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":155.0,"scope":{"scope_id":"scope_233"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":2730.0},"qualifying_outcomes":65,"scope":{"scope_id":"scope_233"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6116},"spend_usd":373.4},{"ad_variant_id":"ad_182","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4620.0},"qualifying_outcomes":110,"scope":{"scope_id":"scope_233"},"secondary":{"limit":8.0,"meets_limit":null,"name":"coastal_collection_return_rate","operator":"<=","status":"unavailable","unit":"percent","value":null},"spend_usd":373.4}]`
- Evidence source IDs: `["case_399","outcome-report_1424","scope_233","secondary-report_780"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $155. Fund ad_123 at scope_233 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_400

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_46","allocation_usd":120.0,"scope":{"scope_id":"scope_902"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8506},"qualifying_outcomes":108,"scope":{"scope_id":"scope_902"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":631.86},{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.7758},"qualifying_outcomes":72,"scope":{"scope_id":"scope_903"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7292},"spend_usd":631.86}]`
- Evidence source IDs: `["ad-limit_324","ad-limit_325","ad-limit_326","case_400","outcome-report_3569","scope_902","scope_903","secondary-report_1767"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_46 at scope_902 for $120.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_401

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_46","allocation_usd":70.0,"scope":{"scope_id":"scope_1423"}},{"ad_variant_id":"ad_47","allocation_usd":50.0,"scope":{"scope_id":"scope_1424"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5213},"qualifying_outcomes":96,"scope":{"scope_id":"scope_1423"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.0303},"spend_usd":434.04},{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0283},"qualifying_outcomes":72,"scope":{"scope_id":"scope_1424"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.2632},"spend_usd":434.04}]`
- Evidence source IDs: `["ad-limit_569","ad-limit_570","ad-limit_571","ad-limit_572","case_401","outcome-report_5092","outcome-report_5094","scope_1423","scope_1424","secondary-report_2439","secondary-report_2440"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_46 at scope_1423 for $70.0, Fund ad_47 at scope_1424 for $50.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_402

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_67","allocation_usd":52.0,"scope":{"scope_id":"scope_1425"}},{"ad_variant_id":"ad_68","allocation_usd":83.0,"scope":{"scope_id":"scope_1426"}}]`
- Unallocated: $10.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0243},"qualifying_outcomes":231,"scope":{"scope_id":"scope_1425"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3333},"spend_usd":1622.61},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.5364},"qualifying_outcomes":154,"scope":{"scope_id":"scope_1426"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.878},"spend_usd":1622.61},{"ad_variant_id":"ad_70","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0866},"qualifying_outcomes":319,"scope":{"scope_id":"scope_1425"},"secondary":{"limit":8.0,"meets_limit":false,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":13.0435},"spend_usd":1622.61}]`
- Evidence source IDs: `["ad-limit_573","ad-limit_574","ad-limit_575","ad-limit_576","case_402","outcome-report_5096","outcome-report_5098","scope_1425","scope_1426","secondary-report_2441","secondary-report_2442"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $145. Fund ad_67 at scope_1425 for $52.0, Fund ad_68 at scope_1426 for $83.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $10.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_404

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_67","allocation_usd":67.0,"scope":{"scope_id":"scope_1427"}},{"ad_variant_id":"ad_68","allocation_usd":78.0,"scope":{"scope_id":"scope_1428"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.7733},"qualifying_outcomes":168,"scope":{"scope_id":"scope_1427"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3333},"spend_usd":1137.92},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.16},"qualifying_outcomes":112,"scope":{"scope_id":"scope_1428"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.878},"spend_usd":1137.92},{"ad_variant_id":"ad_70","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.9048},"qualifying_outcomes":232,"scope":{"scope_id":"scope_1427"},"secondary":{"limit":8.0,"meets_limit":false,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":13.0435},"spend_usd":1137.92}]`
- Evidence source IDs: `["ad-limit_577","ad-limit_578","ad-limit_579","ad-limit_580","case_404","outcome-report_5102","outcome-report_5104","scope_1427","scope_1428","secondary-report_2444","secondary-report_2445"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $145. Fund ad_67 at scope_1427 for $67.0, Fund ad_68 at scope_1428 for $78.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_406

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_114","allocation_usd":72.0,"scope":{"scope_id":"scope_534"}}]`
- Unallocated: $73.00
- Top decision metrics: `[{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.37},"qualifying_outcomes":50,"scope":{"scope_id":"scope_534"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4766},"spend_usd":418.5},{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_534"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":352.45}]`
- Evidence source IDs: `["ad-limit_108","case_406","outcome-report_2349","scope_534","secondary-report_1197"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $145. Fund ad_114 at scope_534 for $72.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $73.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_407

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":125.0,"scope":{"scope_id":"scope_1279"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":2002.0},"qualifying_outcomes":77,"scope":{"scope_id":"scope_1279"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7692},"spend_usd":686.49},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":2002.0},"qualifying_outcomes":77,"scope":{"scope_id":"scope_1279"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.918},"spend_usd":686.49}]`
- Evidence source IDs: `["case_407","outcome-report_4697","scope_1279","secondary-report_2263"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_50 at scope_1279 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_408

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_114","allocation_usd":145.0,"scope":{"scope_id":"scope_536"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1714},"qualifying_outcomes":84,"scope":{"scope_id":"scope_536"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":518.4},{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5474},"qualifying_outcomes":114,"scope":{"scope_id":"scope_536"},"secondary":{"limit":10.0,"meets_limit":false,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":11.0},"spend_usd":518.4}]`
- Evidence source IDs: `["case_408","outcome-report_2358","scope_536","secondary-report_1200"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_114 at scope_536 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_409

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_213","allocation_usd":120.0,"scope":{"scope_id":"scope_1281"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_213","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.8943},"qualifying_outcomes":100,"scope":{"scope_id":"scope_1281"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8235},"spend_usd":689.43},{"ad_variant_id":"ad_212","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.9245},"qualifying_outcomes":87,"scope":{"scope_id":"scope_1281"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8039},"spend_usd":689.43}]`
- Evidence source IDs: `["ad-limit_893","ad-limit_897","case_409","outcome-report_4703","outcome-report_5260","scope_1281","secondary-report_2266"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $120. Fund ad_213 at scope_1281 for $120.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_411

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_171","allocation_usd":120.0,"scope":{"scope_id":"scope_202"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_171","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8143},"qualifying_outcomes":168,"scope":{"scope_id":"scope_202"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":640.8},{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.6286},"qualifying_outcomes":84,"scope":{"scope_id":"scope_202"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":640.8}]`
- Evidence source IDs: `["case_411","outcome-report_1332","scope_202","secondary-report_732"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $120. Fund ad_171 at scope_202 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_412

- Router: `creative_test_only` — Question asks for creative analysis or a future test rather than standard spend only.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_146","allocation_usd":130.0,"scope":{"scope_id":"scope_135"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_146","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5842},"qualifying_outcomes":192,"scope":{"scope_id":"scope_135"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0},"spend_usd":880.16},{"ad_variant_id":"ad_13","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.4631},"qualifying_outcomes":104,"scope":{"scope_id":"scope_135"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.7302},"spend_usd":880.16}]`
- Evidence source IDs: `["case_412","outcome-report_1128","outcome-report_1130","scope_135","secondary-report_626","secondary-report_627"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $130. Fund ad_146 at scope_135 for $130.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for creative analysis or a future test rather than standard spend only.

## case_413

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_127","allocation_usd":160.0,"scope":{"scope_id":"scope_1284"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_127","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.6641},"qualifying_outcomes":198,"scope":{"scope_id":"scope_1284"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1081},"spend_usd":923.49},{"ad_variant_id":"ad_128","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.7006},"qualifying_outcomes":162,"scope":{"scope_id":"scope_1284"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8125},"spend_usd":923.49}]`
- Evidence source IDs: `["case_413","outcome-report_4709","scope_1284","secondary-report_2269"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_127 at scope_1284 for $160.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_414

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $184.00
- Allocations: `[{"ad_variant_id":"ad_92","allocation_usd":73.0,"scope":{"scope_id":"scope_321"}},{"ad_variant_id":"ad_93","allocation_usd":70.0,"scope":{"scope_id":"scope_322"}}]`
- Unallocated: $41.00
- Top decision metrics: `[{"ad_variant_id":"ad_92","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5385},"qualifying_outcomes":26,"scope":{"scope_id":"scope_321"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5472},"spend_usd":92.0},{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.8421},"qualifying_outcomes":19,"scope":{"scope_id":"scope_322"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1633},"spend_usd":92.0},{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.7879},"qualifying_outcomes":33,"scope":{"scope_id":"scope_321"},"secondary":{"limit":10.0,"meets_limit":false,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":13.1148},"spend_usd":92.0}]`
- Evidence source IDs: `["ad-limit_60","ad-limit_61","case_414","outcome-report_1601","outcome-report_1603","scope_321","scope_322","secondary-report_870","secondary-report_871"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $184. Fund ad_92 at scope_321 for $73.0, Fund ad_93 at scope_322 for $70.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $41.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_415

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_166","allocation_usd":145.0,"scope":{"scope_id":"scope_185"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_166","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.2387},"qualifying_outcomes":138,"scope":{"scope_id":"scope_185"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6038},"spend_usd":584.94},{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.9636},"qualifying_outcomes":84,"scope":{"scope_id":"scope_185"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2917},"spend_usd":584.94}]`
- Evidence source IDs: `["case_415","outcome-report_1280","scope_185","secondary-report_704"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $145. Fund ad_166 at scope_185 for $145.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_416

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_107","allocation_usd":80.0,"scope":{"scope_id":"scope_1429"}},{"ad_variant_id":"ad_108","allocation_usd":60.0,"scope":{"scope_id":"scope_1430"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.6172},"qualifying_outcomes":100,"scope":{"scope_id":"scope_1429"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":361.72},{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7595},"qualifying_outcomes":76,"scope":{"scope_id":"scope_1430"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":361.72}]`
- Evidence source IDs: `["ad-limit_581","ad-limit_582","ad-limit_583","ad-limit_584","case_416","outcome-report_5108","outcome-report_5110","scope_1429","scope_1430","secondary-report_2447","secondary-report_2448"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_107 at scope_1429 for $80.0, Fund ad_108 at scope_1430 for $60.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_417

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_24","allocation_usd":140.0,"scope":{"scope_id":"scope_540"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9981},"qualifying_outcomes":84,"scope":{"scope_id":"scope_540"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":335.84},{"ad_variant_id":"ad_25","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2475},"qualifying_outcomes":64,"scope":{"scope_id":"scope_540"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":335.84}]`
- Evidence source IDs: `["case_417","outcome-report_2368","scope_540","secondary-report_1205"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_24 at scope_540 for $140.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_418

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_71","allocation_usd":75.0,"scope":{"scope_id":"scope_543"}}]`
- Unallocated: $75.00
- Top decision metrics: `[{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7811},"qualifying_outcomes":19,"scope":{"scope_id":"scope_542"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.563},"spend_usd":71.84},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.184},"qualifying_outcomes":10,"scope":{"scope_id":"scope_543"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9646},"spend_usd":71.84}]`
- Evidence source IDs: `["ad-limit_109","case_418","outcome-report_2375","scope_542","scope_543","secondary-report_1209"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_71 at scope_543 for $75.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $75.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_419

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_01","allocation_usd":60.0,"scope":{"scope_id":"scope_906"}},{"ad_variant_id":"ad_05","allocation_usd":35.0,"scope":{"scope_id":"scope_907"}}]`
- Unallocated: $25.00
- Top decision metrics: `[{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5586},"qualifying_outcomes":63,"scope":{"scope_id":"scope_906"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.4595},"spend_usd":224.19},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.982},"qualifying_outcomes":45,"scope":{"scope_id":"scope_906"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.375},"spend_usd":224.19},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.6167},"qualifying_outcomes":36,"scope":{"scope_id":"scope_907"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.7345},"spend_usd":238.2}]`
- Evidence source IDs: `["ad-limit_332","case_419","outcome-report_3577","outcome-report_3581","scope_906","scope_907","secondary-report_1771","secondary-report_1773"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_01 at scope_906 for $60.0, Fund ad_05 at scope_907 for $35.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $25.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_421

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_25","allocation_usd":70.0,"scope":{"scope_id":"scope_546"}}]`
- Unallocated: $70.00
- Top decision metrics: `[{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3835},"qualifying_outcomes":20,"scope":{"scope_id":"scope_546"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8333},"spend_usd":107.67},{"ad_variant_id":"ad_25","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.7882},"qualifying_outcomes":11,"scope":{"scope_id":"scope_546"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8252},"spend_usd":107.67}]`
- Evidence source IDs: `["ad-limit_110","case_421","outcome-report_2386","scope_546","secondary-report_1214"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_25 at scope_546 for $70.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $70.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_422

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_05","allocation_usd":60.0,"scope":{"scope_id":"scope_547"}}]`
- Unallocated: $60.00
- Top decision metrics: `[{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1765},"qualifying_outcomes":20,"scope":{"scope_id":"scope_547"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.5238},"spend_usd":83.53},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.5936},"qualifying_outcomes":11,"scope":{"scope_id":"scope_547"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8765},"spend_usd":83.53}]`
- Evidence source IDs: `["ad-limit_111","case_422","outcome-report_2391","scope_547","secondary-report_1216"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_05 at scope_547 for $60.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $60.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_423

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_64","allocation_usd":70.0,"scope":{"scope_id":"scope_909"}}]`
- Unallocated: $70.00
- Top decision metrics: `[{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.4},"qualifying_outcomes":90,"scope":{"scope_id":"scope_909"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":1.9231},"spend_usd":486.0}]`
- Evidence source IDs: `["ad-limit_337","case_423","outcome-report_3586","scope_908","scope_909","secondary-report_1775"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_64 at scope_909 for $70.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $70.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_424

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_157","allocation_usd":120.0,"scope":{"scope_id":"scope_165"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_157","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0393},"qualifying_outcomes":108,"scope":{"scope_id":"scope_165"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0707},"spend_usd":544.24},{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.4662},"qualifying_outcomes":52,"scope":{"scope_id":"scope_165"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":544.24}]`
- Evidence source IDs: `["case_424","outcome-report_1220","scope_165","secondary-report_673"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $120. Fund ad_157 at scope_165 for $120.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_425

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_97","allocation_usd":130.0,"scope":{"scope_id":"scope_1287"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6629},"qualifying_outcomes":168,"scope":{"scope_id":"scope_1287"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.5106},"spend_usd":951.36},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.928},"qualifying_outcomes":120,"scope":{"scope_id":"scope_1287"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8431},"spend_usd":951.36}]`
- Evidence source IDs: `["case_425","outcome-report_4718","scope_1287","secondary-report_2272"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_97 at scope_1287 for $130.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_426

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $181.00
- Allocations: `[{"ad_variant_id":"ad_21","allocation_usd":58.0,"scope":{"scope_id":"scope_297"}},{"ad_variant_id":"ad_23","allocation_usd":77.0,"scope":{"scope_id":"scope_298"}}]`
- Unallocated: $46.00
- Top decision metrics: `[{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.6667},"qualifying_outcomes":24,"scope":{"scope_id":"scope_297"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":112.0},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.2222},"qualifying_outcomes":18,"scope":{"scope_id":"scope_298"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":112.0},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.6129},"qualifying_outcomes":31,"scope":{"scope_id":"scope_297"},"secondary":{"limit":8.0,"meets_limit":false,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.1695},"spend_usd":112.0}]`
- Evidence source IDs: `["ad-limit_24","ad-limit_25","case_426","outcome-report_1529","outcome-report_1531","scope_297","scope_298","secondary-report_834","secondary-report_835"]`
- Comparison statuses: `[]`
- Rationale: Budget $181. Fund ad_21 at scope_297 for $58.0, Fund ad_23 at scope_298 for $77.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $46.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_427

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_185","allocation_usd":125.0,"scope":{"scope_id":"scope_244"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_185","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.7242},"qualifying_outcomes":78,"scope":{"scope_id":"scope_244"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.8696},"spend_usd":212.49},{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.9025},"qualifying_outcomes":36,"scope":{"scope_id":"scope_244"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.6796},"spend_usd":212.49}]`
- Evidence source IDs: `["case_427","outcome-report_1460","scope_244","secondary-report_800"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $125. Fund ad_185 at scope_244 for $125.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_429

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[]`
- Unallocated: $140.00
- Top decision metrics: `[{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1726},"qualifying_outcomes":115,"scope":{"scope_id":"scope_548"},"secondary":{"limit":94.0,"meets_limit":false,"name":"first_attempt_assigned_test_link_share","operator":">=","status":"confirmed","unit":"percent","value":93.0},"spend_usd":479.85},{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6453},"qualifying_outcomes":85,"scope":{"scope_id":"scope_548"},"secondary":{"limit":94.0,"meets_limit":false,"name":"first_attempt_assigned_test_link_share","operator":">=","status":"confirmed","unit":"percent","value":92.0},"spend_usd":479.85}]`
- Evidence source IDs: `["case_429","scope_548"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. No spend is funded. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass first_attempt_assigned_test_link_share >= 94% where the evidence supports it. $140.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_430

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_67","allocation_usd":72.0,"scope":{"scope_id":"scope_913"}},{"ad_variant_id":"ad_68","allocation_usd":35.0,"scope":{"scope_id":"scope_914"}}]`
- Unallocated: $38.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.8044},"qualifying_outcomes":224,"scope":{"scope_id":"scope_913"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.6512},"spend_usd":1076.18},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.687},"qualifying_outcomes":140,"scope":{"scope_id":"scope_913"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4545},"spend_usd":1076.18},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.6671},"qualifying_outcomes":98,"scope":{"scope_id":"scope_914"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":1143.38}]`
- Evidence source IDs: `["ad-limit_338","case_430","outcome-report_3600","outcome-report_3604","scope_913","scope_914","secondary-report_1782","secondary-report_1784"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_67 at scope_913 for $72.0, Fund ad_68 at scope_914 for $35.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $38.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_431

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_24","allocation_usd":140.0,"scope":{"scope_id":"scope_550"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.2434},"qualifying_outcomes":160,"scope":{"scope_id":"scope_550"},"secondary":{"limit":84.0,"meets_limit":true,"name":"intended_audience_share_of_delivered_guides","operator":">=","status":"confirmed","unit":"percent","value":85.7143},"spend_usd":518.95},{"ad_variant_id":"ad_25","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.9193},"qualifying_outcomes":75,"scope":{"scope_id":"scope_550"},"secondary":{"limit":84.0,"meets_limit":null,"name":"intended_audience_share_of_delivered_guides","operator":">=","status":"unavailable","unit":"percent","value":null},"spend_usd":518.95}]`
- Evidence source IDs: `["case_431","outcome-report_2402","outcome-report_2405","scope_550","secondary-report_2503"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_24 at scope_550 for $140.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass intended_audience_share_of_delivered_guides >= 84% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_432

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_23","allocation_usd":67.0,"scope":{"scope_id":"scope_552"}}]`
- Unallocated: $68.00
- Top decision metrics: `[{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.132},"qualifying_outcomes":50,"scope":{"scope_id":"scope_552"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0606},"spend_usd":406.6},{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_552"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.9701},"spend_usd":342.35}]`
- Evidence source IDs: `["ad-limit_112","case_432","outcome-report_2410","scope_552","secondary-report_1224"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $135. Fund ad_23 at scope_552 for $67.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $68.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_433

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_24","allocation_usd":110.0,"scope":{"scope_id":"scope_253"}}]`
- Unallocated: $30.00
- Top decision metrics: `[{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2941},"qualifying_outcomes":17,"scope":{"scope_id":"scope_253"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":90.0}]`
- Evidence source IDs: `["ad-limit_697","ad-limit_698","case_433","outcome-report_1486","scope_253","secondary-report_813"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_24 at scope_253 for $110.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $30.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_434

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_64","allocation_usd":140.0,"scope":{"scope_id":"scope_918"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6793},"qualifying_outcomes":195,"scope":{"scope_id":"scope_918"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.6316},"spend_usd":1107.47},{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.4656},"qualifying_outcomes":117,"scope":{"scope_id":"scope_916"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.381},"spend_usd":1107.47}]`
- Evidence source IDs: `["case_434","outcome-report_3613","scope_916","scope_918","secondary-report_1788"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_64 at scope_918 for $140.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_435

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_220","allocation_usd":160.0,"scope":{"scope_id":"scope_1289"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_220","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.9646},"qualifying_outcomes":224,"scope":{"scope_id":"scope_1289"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":664.08},{"ad_variant_id":"ad_221","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.3882},"qualifying_outcomes":196,"scope":{"scope_id":"scope_1289"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.383},"spend_usd":664.08}]`
- Evidence source IDs: `["ad-limit_943","ad-limit_946","case_435","outcome-report_4729","outcome-report_5277","scope_1289","secondary-report_2276"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $160. Fund ad_220 at scope_1289 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_436

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_68","allocation_usd":72.0,"scope":{"scope_id":"scope_920"}}]`
- Unallocated: $73.00
- Top decision metrics: `[{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.62},"qualifying_outcomes":156,"scope":{"scope_id":"scope_920"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.3492},"spend_usd":1344.72}]`
- Evidence source IDs: `["ad-limit_343","case_436","outcome-report_3617","scope_919","scope_920","secondary-report_1790"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_68 at scope_920 for $72.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $73.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_437

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_127","allocation_usd":160.0,"scope":{"scope_id":"scope_237"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_127","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8293},"qualifying_outcomes":112,"scope":{"scope_id":"scope_237"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.7912},"spend_usd":652.88},{"ad_variant_id":"ad_183","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5483},"qualifying_outcomes":184,"scope":{"scope_id":"scope_237"},"secondary":{"limit":10.0,"meets_limit":null,"name":"featured_bar_substitution_rate","operator":"<=","status":"unavailable","unit":"percent","value":null},"spend_usd":652.88}]`
- Evidence source IDs: `["case_437","outcome-report_1436","scope_237","secondary-report_787"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $160. Fund ad_127 at scope_237 for $160.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_438

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_163","allocation_usd":135.0,"scope":{"scope_id":"scope_179"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_163","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8327},"qualifying_outcomes":156,"scope":{"scope_id":"scope_179"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.8108},"spend_usd":597.9},{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.3042},"qualifying_outcomes":72,"scope":{"scope_id":"scope_179"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":11.236},"spend_usd":597.9}]`
- Evidence source IDs: `["case_438","outcome-report_1262","scope_179","secondary-report_695"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $135. Fund ad_163 at scope_179 for $135.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_440

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_28","allocation_usd":65.0,"scope":{"scope_id":"scope_556"}}]`
- Unallocated: $80.00
- Top decision metrics: `[{"ad_variant_id":"ad_28","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":88.0},"qualifying_outcomes":88,"scope":{"scope_id":"scope_556"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":447.08},{"ad_variant_id":"ad_29","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":64.0},"qualifying_outcomes":64,"scope":{"scope_id":"scope_556"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4627},"spend_usd":447.08}]`
- Evidence source IDs: `["ad-limit_710","ad-limit_711","case_440","outcome-report_2424","scope_556","secondary-report_1229"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_28 at scope_556 for $65.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $80.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_441

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_47","allocation_usd":60.0,"scope":{"scope_id":"scope_921"}},{"ad_variant_id":"ad_47","allocation_usd":35.0,"scope":{"scope_id":"scope_922"}}]`
- Unallocated: $25.00
- Top decision metrics: `[{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.6153},"qualifying_outcomes":57,"scope":{"scope_id":"scope_921"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8394},"spend_usd":206.07},{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2838},"qualifying_outcomes":39,"scope":{"scope_id":"scope_921"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0606},"spend_usd":206.07},{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.298},"qualifying_outcomes":30,"scope":{"scope_id":"scope_922"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.8387},"spend_usd":218.94}]`
- Evidence source IDs: `["ad-limit_345","case_441","outcome-report_3621","outcome-report_3623","scope_921","scope_922","secondary-report_1792","secondary-report_1793"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_47 at scope_921 for $60.0, Fund ad_47 at scope_922 for $35.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $25.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_442

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_13","allocation_usd":62.0,"scope":{"scope_id":"scope_293"}},{"ad_variant_id":"ad_12","allocation_usd":58.0,"scope":{"scope_id":"scope_294"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_13","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":23.0},"qualifying_outcomes":23,"scope":{"scope_id":"scope_293"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":105.0},{"ad_variant_id":"ad_12","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":18.0},"qualifying_outcomes":18,"scope":{"scope_id":"scope_294"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":105.0},{"ad_variant_id":"ad_12","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":30.0},"qualifying_outcomes":30,"scope":{"scope_id":"scope_293"},"secondary":{"limit":10.0,"meets_limit":false,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":12.069},"spend_usd":105.0}]`
- Evidence source IDs: `["ad-limit_18","ad-limit_19","case_442","outcome-report_1517","outcome-report_1519","scope_293","scope_294","secondary-report_828","secondary-report_829"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_13 at scope_293 for $62.0, Fund ad_12 at scope_294 for $58.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_443

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_63","allocation_usd":140.0,"scope":{"scope_id":"scope_923"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.269},"qualifying_outcomes":231,"scope":{"scope_id":"scope_923"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.5424},"spend_usd":986.15},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.9767},"qualifying_outcomes":165,"scope":{"scope_id":"scope_924"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":1.9231},"spend_usd":986.15}]`
- Evidence source IDs: `["ad-limit_346","ad-limit_347","ad-limit_348","case_443","outcome-report_3626","scope_923","scope_924","secondary-report_1794"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_63 at scope_923 for $140.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_444

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_85","allocation_usd":60.0,"scope":{"scope_id":"scope_925"}},{"ad_variant_id":"ad_86","allocation_usd":35.0,"scope":{"scope_id":"scope_926"}}]`
- Unallocated: $25.00
- Top decision metrics: `[{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8281},"qualifying_outcomes":147,"scope":{"scope_id":"scope_925"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6471},"spend_usd":562.73},{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3593},"qualifying_outcomes":105,"scope":{"scope_id":"scope_925"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":562.73},{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.1183},"qualifying_outcomes":84,"scope":{"scope_id":"scope_926"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":597.94}]`
- Evidence source IDs: `["ad-limit_351","case_444","outcome-report_3632","outcome-report_3634","scope_925","scope_926","secondary-report_1797","secondary-report_1798"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_85 at scope_925 for $60.0, Fund ad_86 at scope_926 for $35.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $25.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_446

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $176.00
- Allocations: `[{"ad_variant_id":"ad_102","allocation_usd":51.0,"scope":{"scope_id":"scope_323"}},{"ad_variant_id":"ad_101","allocation_usd":71.0,"scope":{"scope_id":"scope_324"}}]`
- Unallocated: $54.00
- Top decision metrics: `[{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0476},"qualifying_outcomes":21,"scope":{"scope_id":"scope_323"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.1667},"spend_usd":106.0},{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0667},"qualifying_outcomes":15,"scope":{"scope_id":"scope_324"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":106.0},{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7857},"qualifying_outcomes":28,"scope":{"scope_id":"scope_323"},"secondary":{"limit":8.0,"meets_limit":false,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.7143},"spend_usd":106.0}]`
- Evidence source IDs: `["ad-limit_63","ad-limit_64","case_446","outcome-report_1607","outcome-report_1609","scope_323","scope_324","secondary-report_873","secondary-report_874"]`
- Comparison statuses: `[]`
- Rationale: Budget $176. Fund ad_102 at scope_323 for $51.0, Fund ad_101 at scope_324 for $71.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $54.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_447

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_05","allocation_usd":120.0,"scope":{"scope_id":"scope_930"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.0938},"qualifying_outcomes":84,"scope":{"scope_id":"scope_930"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.4651},"spend_usd":259.88},{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.1212},"qualifying_outcomes":32,"scope":{"scope_id":"scope_930"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8837},"spend_usd":259.88}]`
- Evidence source IDs: `["case_447","outcome-report_3650","scope_930","secondary-report_1805"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_05 at scope_930 for $120.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_448

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_97","allocation_usd":130.0,"scope":{"scope_id":"scope_1292"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8779},"qualifying_outcomes":140,"scope":{"scope_id":"scope_1292"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.5106},"spend_usd":822.9},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.229},"qualifying_outcomes":100,"scope":{"scope_id":"scope_1292"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8431},"spend_usd":822.9}]`
- Evidence source IDs: `["case_448","outcome-report_4733","scope_1292","secondary-report_2278"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_97 at scope_1292 for $130.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_449

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_173","allocation_usd":125.0,"scope":{"scope_id":"scope_206"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_173","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3238},"qualifying_outcomes":120,"scope":{"scope_id":"scope_206"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.1966},"spend_usd":638.85},{"ad_variant_id":"ad_92","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.8285},"qualifying_outcomes":65,"scope":{"scope_id":"scope_206"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.3458},"spend_usd":638.85}]`
- Evidence source IDs: `["case_449","outcome-report_1344","outcome-report_1346","scope_206","secondary-report_738","secondary-report_739"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $125. Fund ad_173 at scope_206 for $125.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_450

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_128","allocation_usd":160.0,"scope":{"scope_id":"scope_933"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_128","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.9886},"qualifying_outcomes":105,"scope":{"scope_id":"scope_933"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":523.8},{"ad_variant_id":"ad_127","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":13.095},"qualifying_outcomes":40,"scope":{"scope_id":"scope_933"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.9444},"spend_usd":523.8}]`
- Evidence source IDs: `["case_450","outcome-report_3662","scope_932","scope_933","secondary-report_1811"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_128 at scope_933 for $160.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_451

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":125.0,"scope":{"scope_id":"scope_1294"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":2288.0},"qualifying_outcomes":88,"scope":{"scope_id":"scope_1294"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7692},"spend_usd":719.12},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":2288.0},"qualifying_outcomes":88,"scope":{"scope_id":"scope_1294"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.918},"spend_usd":719.12}]`
- Evidence source IDs: `["case_451","outcome-report_4741","scope_1294","secondary-report_2281"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_50 at scope_1294 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_452

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_71","allocation_usd":150.0,"scope":{"scope_id":"scope_1296"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0888},"qualifying_outcomes":96,"scope":{"scope_id":"scope_1296"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":488.52},{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0888},"qualifying_outcomes":96,"scope":{"scope_id":"scope_1297"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":488.52}]`
- Evidence source IDs: `["case_452","outcome-report_4747","scope_1296","scope_1297","secondary-report_2284"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_71 at scope_1296 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_453

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_98","allocation_usd":130.0,"scope":{"scope_id":"scope_558"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1},"qualifying_outcomes":128,"scope":{"scope_id":"scope_558"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":652.8},{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8857},"qualifying_outcomes":168,"scope":{"scope_id":"scope_558"},"secondary":{"limit":10.0,"meets_limit":false,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":11.0},"spend_usd":652.8}]`
- Evidence source IDs: `["case_453","outcome-report_2433","scope_558","secondary-report_1233"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_98 at scope_558 for $130.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_454

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_215","allocation_usd":155.0,"scope":{"scope_id":"scope_1299"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_215","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.242},"qualifying_outcomes":217,"scope":{"scope_id":"scope_1299"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.9701},"spend_usd":703.52},{"ad_variant_id":"ad_214","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.6834},"qualifying_outcomes":191,"scope":{"scope_id":"scope_1299"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.7619},"spend_usd":703.52}]`
- Evidence source IDs: `["ad-limit_907","ad-limit_910","case_454","outcome-report_4755","outcome-report_5265","scope_1299","secondary-report_2288"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $155. Fund ad_215 at scope_1299 for $155.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_455

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_216","allocation_usd":120.0,"scope":{"scope_id":"scope_1301"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_216","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.6933},"qualifying_outcomes":189,"scope":{"scope_id":"scope_1301"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4627},"spend_usd":509.04},{"ad_variant_id":"ad_217","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.0851},"qualifying_outcomes":165,"scope":{"scope_id":"scope_1301"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8125},"spend_usd":509.04}]`
- Evidence source IDs: `["ad-limit_917","ad-limit_921","case_455","outcome-report_4759","outcome-report_5268","scope_1301","secondary-report_2290"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $120. Fund ad_216 at scope_1301 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_456

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_195","allocation_usd":160.0,"scope":{"scope_id":"scope_1303"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_195","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1029},"qualifying_outcomes":189,"scope":{"scope_id":"scope_1303"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5574},"spend_usd":775.44},{"ad_variant_id":"ad_194","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.6996},"qualifying_outcomes":165,"scope":{"scope_id":"scope_1303"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4627},"spend_usd":775.44}]`
- Evidence source IDs: `["ad-limit_785","ad-limit_789","case_456","outcome-report_4765","outcome-report_5224","scope_1303","secondary-report_2293"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $160. Fund ad_195 at scope_1303 for $160.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_457

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_167","allocation_usd":150.0,"scope":{"scope_id":"scope_189"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_167","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.3485},"qualifying_outcomes":81,"scope":{"scope_id":"scope_189"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.422},"spend_usd":352.23},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.3381},"qualifying_outcomes":48,"scope":{"scope_id":"scope_189"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.1743},"spend_usd":352.23}]`
- Evidence source IDs: `["ad-limit_706","case_457","outcome-report_1292","outcome-report_1294","scope_189","secondary-report_711","secondary-report_712"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $150. Fund ad_167 at scope_189 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_458

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_159","allocation_usd":125.0,"scope":{"scope_id":"scope_169"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_159","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4186.0},"qualifying_outcomes":161,"scope":{"scope_id":"scope_169"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0796},"spend_usd":728.28},{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":2548.0},"qualifying_outcomes":98,"scope":{"scope_id":"scope_169"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":728.28}]`
- Evidence source IDs: `["case_458","outcome-report_1232","scope_169","secondary-report_679"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $125. Fund ad_159 at scope_169 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_459

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_24","allocation_usd":110.0,"scope":{"scope_id":"scope_1306"}}]`
- Unallocated: $30.00
- Top decision metrics: `[{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2886},"qualifying_outcomes":14,"scope":{"scope_id":"scope_1306"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.6512},"spend_usd":74.04},{"ad_variant_id":"ad_25","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.404},"qualifying_outcomes":10,"scope":{"scope_id":"scope_1306"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.383},"spend_usd":74.04}]`
- Evidence source IDs: `["ad-limit_700","ad-limit_701","case_459","outcome-report_4771","scope_1306","secondary-report_2296"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_24 at scope_1306 for $110.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $30.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_460

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":155.0,"scope":{"scope_id":"scope_935"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":12012.0},"qualifying_outcomes":286,"scope":{"scope_id":"scope_935"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7692},"spend_usd":1253.98},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":7644.0},"qualifying_outcomes":182,"scope":{"scope_id":"scope_935"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.4118},"spend_usd":1253.98}]`
- Evidence source IDs: `["case_460","outcome-report_3668","scope_935","scope_936","secondary-report_1814"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_123 at scope_935 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_461

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_97","allocation_usd":130.0,"scope":{"scope_id":"scope_560"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.6924},"qualifying_outcomes":210,"scope":{"scope_id":"scope_560"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":775.4},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.8462},"qualifying_outcomes":160,"scope":{"scope_id":"scope_560"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":775.4}]`
- Evidence source IDs: `["case_461","outcome-report_2437","scope_560","secondary-report_1235"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_97 at scope_560 for $130.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_462

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_11","allocation_usd":62.0,"scope":{"scope_id":"scope_939"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":110.0},"qualifying_outcomes":110,"scope":{"scope_id":"scope_939"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.5316},"spend_usd":994.18}]`
- Evidence source IDs: `["ad-limit_357","case_462","outcome-report_3682","scope_938","scope_939","secondary-report_1821"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_11 at scope_939 for $62.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_463

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_92","allocation_usd":62.0,"scope":{"scope_id":"scope_940"}},{"ad_variant_id":"ad_93","allocation_usd":35.0,"scope":{"scope_id":"scope_941"}}]`
- Unallocated: $28.00
- Top decision metrics: `[{"ad_variant_id":"ad_92","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.3115},"qualifying_outcomes":200,"scope":{"scope_id":"scope_940"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":662.3},{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7307},"qualifying_outcomes":140,"scope":{"scope_id":"scope_940"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5},"spend_usd":662.3},{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.3973},"qualifying_outcomes":110,"scope":{"scope_id":"scope_941"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.7619},"spend_usd":703.7}]`
- Evidence source IDs: `["ad-limit_358","case_463","outcome-report_3684","outcome-report_3688","scope_940","scope_941","secondary-report_1822","secondary-report_1824"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_92 at scope_940 for $62.0, Fund ad_93 at scope_941 for $35.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $28.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_464

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_11","allocation_usd":125.0,"scope":{"scope_id":"scope_943"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":92.0},"qualifying_outcomes":92,"scope":{"scope_id":"scope_943"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.3333},"spend_usd":388.4},{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":40.0},"qualifying_outcomes":40,"scope":{"scope_id":"scope_943"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.4722},"spend_usd":388.4}]`
- Evidence source IDs: `["case_464","outcome-report_3697","scope_943","secondary-report_1828"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_11 at scope_943 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_465

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_37","allocation_usd":57.0,"scope":{"scope_id":"scope_1431"}},{"ad_variant_id":"ad_38","allocation_usd":88.0,"scope":{"scope_id":"scope_1432"}}]`
- Unallocated: $10.00
- Top decision metrics: `[{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0358},"qualifying_outcomes":190,"scope":{"scope_id":"scope_1431"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":1336.8},{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.14},"qualifying_outcomes":120,"scope":{"scope_id":"scope_1432"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5901},"spend_usd":1336.8},{"ad_variant_id":"ad_154","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.9511},"qualifying_outcomes":270,"scope":{"scope_id":"scope_1431"},"secondary":{"limit":8.0,"meets_limit":false,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":13.4021},"spend_usd":1336.8}]`
- Evidence source IDs: `["ad-limit_585","ad-limit_586","ad-limit_587","ad-limit_588","case_465","outcome-report_5112","outcome-report_5114","scope_1431","scope_1432","secondary-report_2449","secondary-report_2450"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $155. Fund ad_37 at scope_1431 for $57.0, Fund ad_38 at scope_1432 for $88.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $10.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_466

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_11","allocation_usd":125.0,"scope":{"scope_id":"scope_562"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":153.0},"qualifying_outcomes":153,"scope":{"scope_id":"scope_562"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.0},"spend_usd":809.28},{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":198.0},"qualifying_outcomes":198,"scope":{"scope_id":"scope_562"},"secondary":{"limit":6.0,"meets_limit":false,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0},"spend_usd":809.28}]`
- Evidence source IDs: `["case_466","outcome-report_2445","scope_562","secondary-report_1239"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_11 at scope_562 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_467

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_13","allocation_usd":130.0,"scope":{"scope_id":"scope_945"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_13","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.3179},"qualifying_outcomes":209,"scope":{"scope_id":"scope_945"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":1320.44},{"ad_variant_id":"ad_12","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.2338},"qualifying_outcomes":143,"scope":{"scope_id":"scope_946"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.4516},"spend_usd":1320.44}]`
- Evidence source IDs: `["ad-limit_360","ad-limit_361","ad-limit_362","case_467","outcome-report_3703","scope_945","scope_946","secondary-report_1831"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_13 at scope_945 for $130.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_468

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":155.0,"scope":{"scope_id":"scope_947"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":10626.0},"qualifying_outcomes":253,"scope":{"scope_id":"scope_947"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.7619},"spend_usd":804.1},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":7854.0},"qualifying_outcomes":187,"scope":{"scope_id":"scope_948"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.3478},"spend_usd":804.1}]`
- Evidence source IDs: `["ad-limit_364","ad-limit_365","ad-limit_366","case_468","outcome-report_3707","scope_947","scope_948","secondary-report_1833"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_123 at scope_947 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_469

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_37","allocation_usd":155.0,"scope":{"scope_id":"scope_1309"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3107},"qualifying_outcomes":150,"scope":{"scope_id":"scope_1309"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4054},"spend_usd":796.6},{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.2418},"qualifying_outcomes":110,"scope":{"scope_id":"scope_1309"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":796.6}]`
- Evidence source IDs: `["case_469","outcome-report_4779","scope_1309","secondary-report_2299"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_37 at scope_1309 for $155.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_470

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_102","allocation_usd":135.0,"scope":{"scope_id":"scope_564"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_102","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":306,"scope":{"scope_id":"scope_564"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":988.47},{"ad_variant_id":"ad_101","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":144,"scope":{"scope_id":"scope_564"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.1856},"spend_usd":988.47}]`
- Evidence source IDs: `["ad-limit_742","case_470","outcome-report_2449","outcome-report_2452","scope_564","secondary-report_1241"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_102 at scope_564 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_471

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_153","allocation_usd":150.0,"scope":{"scope_id":"scope_152"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_153","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3348},"qualifying_outcomes":184,"scope":{"scope_id":"scope_152"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.1954},"spend_usd":981.6},{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.7643},"qualifying_outcomes":112,"scope":{"scope_id":"scope_152"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.7379},"spend_usd":981.6}]`
- Evidence source IDs: `["case_471","outcome-report_1180","scope_152","secondary-report_652"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $150. Fund ad_153 at scope_152 for $150.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_472

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_51","allocation_usd":62.0,"scope":{"scope_id":"scope_949"}},{"ad_variant_id":"ad_51","allocation_usd":35.0,"scope":{"scope_id":"scope_950"}}]`
- Unallocated: $28.00
- Top decision metrics: `[{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4784.0},"qualifying_outcomes":184,"scope":{"scope_id":"scope_949"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4545},"spend_usd":553.6},{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":3536.0},"qualifying_outcomes":136,"scope":{"scope_id":"scope_949"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":553.6},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":2912.0},"qualifying_outcomes":112,"scope":{"scope_id":"scope_950"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4264},"spend_usd":588.16}]`
- Evidence source IDs: `["ad-limit_369","case_472","outcome-report_3713","outcome-report_3715","scope_949","scope_950","secondary-report_1836","secondary-report_1837"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_51 at scope_949 for $62.0, Fund ad_51 at scope_950 for $35.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $28.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_473

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_38","allocation_usd":77.0,"scope":{"scope_id":"scope_952"}}]`
- Unallocated: $78.00
- Top decision metrics: `[{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":14.0987},"qualifying_outcomes":56,"scope":{"scope_id":"scope_952"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.2632},"spend_usd":789.53}]`
- Evidence source IDs: `["ad-limit_373","case_473","outcome-report_3720","scope_951","scope_952","secondary-report_1839"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_38 at scope_952 for $77.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $78.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_474

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_182","allocation_usd":155.0,"scope":{"scope_id":"scope_231"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_182","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":7392.0},"qualifying_outcomes":176,"scope":{"scope_id":"scope_231"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5269},"spend_usd":642.32},{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4368.0},"qualifying_outcomes":104,"scope":{"scope_id":"scope_231"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6116},"spend_usd":642.32}]`
- Evidence source IDs: `["case_474","outcome-report_1420","scope_231","secondary-report_778"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $155. Fund ad_182 at scope_231 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_477

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_13","allocation_usd":57.0,"scope":{"scope_id":"scope_568"}}]`
- Unallocated: $73.00
- Top decision metrics: `[{"ad_variant_id":"ad_13","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":253.0},"qualifying_outcomes":253,"scope":{"scope_id":"scope_568"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8947},"spend_usd":1183.49},{"ad_variant_id":"ad_12","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":187.0},"qualifying_outcomes":187,"scope":{"scope_id":"scope_568"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":1183.49}]`
- Evidence source IDs: `["ad-limit_721","case_477","outcome-report_2462","scope_568","secondary-report_1247"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_13 at scope_568 for $57.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $73.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_479

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_181","allocation_usd":150.0,"scope":{"scope_id":"scope_227"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_181","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8724},"qualifying_outcomes":189,"scope":{"scope_id":"scope_227"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.7379},"spend_usd":1109.88},{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.2767},"qualifying_outcomes":108,"scope":{"scope_id":"scope_227"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.322},"spend_usd":1109.88}]`
- Evidence source IDs: `["case_479","outcome-report_1408","scope_227","secondary-report_771"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $150. Fund ad_181 at scope_227 for $150.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_480

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_58","allocation_usd":135.0,"scope":{"scope_id":"scope_955"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1674},"qualifying_outcomes":76,"scope":{"scope_id":"scope_955"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.75},"spend_usd":392.72},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.5523},"qualifying_outcomes":52,"scope":{"scope_id":"scope_956"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.2105},"spend_usd":392.72}]`
- Evidence source IDs: `["ad-limit_378","ad-limit_379","ad-limit_380","case_480","outcome-report_3726","scope_955","scope_956","secondary-report_1842"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_58 at scope_955 for $135.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_481

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_107","allocation_usd":140.0,"scope":{"scope_id":"scope_572"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7263},"qualifying_outcomes":76,"scope":{"scope_id":"scope_572"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.0},"spend_usd":283.2},{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0571},"qualifying_outcomes":56,"scope":{"scope_id":"scope_572"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":283.2}]`
- Evidence source IDs: `["case_481","outcome-report_2475","scope_572","secondary-report_1253"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_107 at scope_572 for $140.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_482

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_101","allocation_usd":67.0,"scope":{"scope_id":"scope_574"}}]`
- Unallocated: $68.00
- Top decision metrics: `[{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.25},"qualifying_outcomes":48,"scope":{"scope_id":"scope_574"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.9406},"spend_usd":540.0},{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_574"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":454.72}]`
- Evidence source IDs: `["ad-limit_113","case_482","outcome-report_2482","scope_574","secondary-report_1257"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $135. Fund ad_101 at scope_574 for $67.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $68.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_483

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_67","allocation_usd":145.0,"scope":{"scope_id":"scope_1312"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5544},"qualifying_outcomes":180,"scope":{"scope_id":"scope_1312"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.4444},"spend_usd":999.8},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.1414},"qualifying_outcomes":140,"scope":{"scope_id":"scope_1312"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.383},"spend_usd":999.8}]`
- Evidence source IDs: `["case_483","outcome-report_4787","scope_1312","secondary-report_2302"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_67 at scope_1312 for $145.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_484

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_63","allocation_usd":140.0,"scope":{"scope_id":"scope_957"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2082},"qualifying_outcomes":153,"scope":{"scope_id":"scope_957"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.6667},"spend_usd":796.86},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.3783},"qualifying_outcomes":108,"scope":{"scope_id":"scope_959"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.0675},"spend_usd":796.86}]`
- Evidence source IDs: `["case_484","outcome-report_3730","scope_957","scope_959","secondary-report_1844"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_63 at scope_957 for $140.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_485

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_46","allocation_usd":120.0,"scope":{"scope_id":"scope_1315"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_46","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.797},"qualifying_outcomes":80,"scope":{"scope_id":"scope_1315"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.0816},"spend_usd":383.76},{"ad_variant_id":"ad_47","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.9962},"qualifying_outcomes":64,"scope":{"scope_id":"scope_1315"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.1224},"spend_usd":383.76}]`
- Evidence source IDs: `["case_485","outcome-report_4795","scope_1315","secondary-report_2305"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_46 at scope_1315 for $120.0. Plans use settled unique_confirmed_ai_factory_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_486

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_165","allocation_usd":140.0,"scope":{"scope_id":"scope_183"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_165","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.2496},"qualifying_outcomes":189,"scope":{"scope_id":"scope_183"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.3478},"spend_usd":614.18},{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.7492},"qualifying_outcomes":91,"scope":{"scope_id":"scope_183"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.6585},"spend_usd":614.18}]`
- Evidence source IDs: `["case_486","outcome-report_1274","scope_183","secondary-report_701"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $140. Fund ad_165 at scope_183 for $140.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_487

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_05","allocation_usd":60.0,"scope":{"scope_id":"scope_576"}}]`
- Unallocated: $60.00
- Top decision metrics: `[{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.1227},"qualifying_outcomes":11,"scope":{"scope_id":"scope_576"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8765},"spend_usd":89.35},{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_576"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.5238},"spend_usd":89.35}]`
- Evidence source IDs: `["ad-limit_114","case_487","outcome-report_2490","scope_576","secondary-report_1260"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_05 at scope_576 for $60.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $60.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_488

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_75","allocation_usd":155.0,"scope":{"scope_id":"scope_961"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.2264},"qualifying_outcomes":88,"scope":{"scope_id":"scope_961"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.625},"spend_usd":283.92},{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4363},"qualifying_outcomes":64,"scope":{"scope_id":"scope_962"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.0685},"spend_usd":283.92}]`
- Evidence source IDs: `["ad-limit_382","ad-limit_383","ad-limit_384","case_488","outcome-report_3738","scope_961","scope_962","secondary-report_1848"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_75 at scope_961 for $155.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_490

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $204.00
- Allocations: `[{"ad_variant_id":"ad_75","allocation_usd":85.0,"scope":{"scope_id":"scope_317"}},{"ad_variant_id":"ad_76","allocation_usd":78.0,"scope":{"scope_id":"scope_318"}}]`
- Unallocated: $41.00
- Top decision metrics: `[{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5217},"qualifying_outcomes":23,"scope":{"scope_id":"scope_317"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":16.0},"spend_usd":104.0},{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.5},"qualifying_outcomes":16,"scope":{"scope_id":"scope_318"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.2174},"spend_usd":104.0},{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.4667},"qualifying_outcomes":30,"scope":{"scope_id":"scope_317"},"secondary":{"limit":18.0,"meets_limit":false,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":20.6897},"spend_usd":104.0}]`
- Evidence source IDs: `["ad-limit_54","ad-limit_55","case_490","outcome-report_1589","outcome-report_1591","scope_317","scope_318","secondary-report_864","secondary-report_865"]`
- Comparison statuses: `[]`
- Rationale: Budget $204. Fund ad_75 at scope_317 for $85.0, Fund ad_76 at scope_318 for $78.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $41.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_491

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_132","allocation_usd":120.0,"scope":{"scope_id":"scope_964"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5646},"qualifying_outcomes":182,"scope":{"scope_id":"scope_964"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":648.76},{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.1292},"qualifying_outcomes":91,"scope":{"scope_id":"scope_964"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8534},"spend_usd":648.76}]`
- Evidence source IDs: `["case_491","outcome-report_3748","scope_964","secondary-report_1853"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_132 at scope_964 for $120.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_492

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_124","allocation_usd":77.0,"scope":{"scope_id":"scope_967"}}]`
- Unallocated: $78.00
- Top decision metrics: `[{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":8568.0},"qualifying_outcomes":204,"scope":{"scope_id":"scope_967"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.3478},"spend_usd":943.32}]`
- Evidence source IDs: `["ad-limit_389","case_492","outcome-report_3756","scope_966","scope_967","secondary-report_1857"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_124 at scope_967 for $77.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $78.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_494

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":125.0,"scope":{"scope_id":"scope_1318"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":320.0},"qualifying_outcomes":320,"scope":{"scope_id":"scope_1318"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.7027},"spend_usd":1195.36},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":256.0},"qualifying_outcomes":256,"scope":{"scope_id":"scope_1318"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.0},"spend_usd":1195.36}]`
- Evidence source IDs: `["case_494","outcome-report_4803","scope_1318","secondary-report_2308"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_09 at scope_1318 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_495

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_131","allocation_usd":70.0,"scope":{"scope_id":"scope_1433"}},{"ad_variant_id":"ad_132","allocation_usd":50.0,"scope":{"scope_id":"scope_1434"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.5},"qualifying_outcomes":84,"scope":{"scope_id":"scope_1433"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":546.0},{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.1},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1434"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.9444},"spend_usd":546.0}]`
- Evidence source IDs: `["ad-limit_589","ad-limit_590","ad-limit_591","ad-limit_592","case_495","outcome-report_5118","outcome-report_5120","scope_1433","scope_1434","secondary-report_2452","secondary-report_2453"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_131 at scope_1433 for $70.0, Fund ad_132 at scope_1434 for $50.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_497

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_113","allocation_usd":145.0,"scope":{"scope_id":"scope_581"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4768},"qualifying_outcomes":152,"scope":{"scope_id":"scope_581"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":680.48},{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0757},"qualifying_outcomes":112,"scope":{"scope_id":"scope_581"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":680.48}]`
- Evidence source IDs: `["case_497","outcome-report_2506","scope_581","secondary-report_1267"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_113 at scope_581 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_498

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_68","allocation_usd":72.0,"scope":{"scope_id":"scope_583"}}]`
- Unallocated: $73.00
- Top decision metrics: `[{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.5969},"qualifying_outcomes":13,"scope":{"scope_id":"scope_583"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4054},"spend_usd":111.76},{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_583"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":111.76}]`
- Evidence source IDs: `["ad-limit_115","case_498","outcome-report_2513","scope_583","secondary-report_1271"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_68 at scope_583 for $72.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $73.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_499

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_41","allocation_usd":160.0,"scope":{"scope_id":"scope_970"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_41","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4419},"qualifying_outcomes":273,"scope":{"scope_id":"scope_970"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9365},"spend_usd":1212.64},{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.2187},"qualifying_outcomes":195,"scope":{"scope_id":"scope_971"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.878},"spend_usd":1212.64}]`
- Evidence source IDs: `["ad-limit_392","ad-limit_393","ad-limit_394","case_499","outcome-report_3765","scope_970","scope_971","secondary-report_1861"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_41 at scope_970 for $160.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_500

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_139","allocation_usd":75.0,"scope":{"scope_id":"scope_1435"}},{"ad_variant_id":"ad_140","allocation_usd":55.0,"scope":{"scope_id":"scope_1436"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2133},"qualifying_outcomes":168,"scope":{"scope_id":"scope_1435"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.1503},"spend_usd":875.84},{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.9511},"qualifying_outcomes":126,"scope":{"scope_id":"scope_1436"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.9286},"spend_usd":875.84}]`
- Evidence source IDs: `["ad-limit_593","ad-limit_594","ad-limit_595","ad-limit_596","case_500","outcome-report_5122","outcome-report_5124","scope_1435","scope_1436","secondary-report_2454","secondary-report_2455"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_139 at scope_1435 for $75.0, Fund ad_140 at scope_1436 for $55.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_501

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_164","allocation_usd":140.0,"scope":{"scope_id":"scope_181"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_164","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1904},"qualifying_outcomes":162,"scope":{"scope_id":"scope_181"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.7383},"spend_usd":516.84},{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.6262},"qualifying_outcomes":78,"scope":{"scope_id":"scope_181"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.6585},"spend_usd":516.84}]`
- Evidence source IDs: `["case_501","outcome-report_1268","scope_181","secondary-report_698"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $140. Fund ad_164 at scope_181 for $140.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_502

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_01","allocation_usd":120.0,"scope":{"scope_id":"scope_1321"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3394},"qualifying_outcomes":64,"scope":{"scope_id":"scope_1321"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":341.72},{"ad_variant_id":"ad_05","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.1192},"qualifying_outcomes":48,"scope":{"scope_id":"scope_1321"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.2308},"spend_usd":341.72}]`
- Evidence source IDs: `["case_502","outcome-report_4812","scope_1321","secondary-report_2311"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_01 at scope_1321 for $120.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_503

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_186","allocation_usd":125.0,"scope":{"scope_id":"scope_246"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_186","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1219},"qualifying_outcomes":104,"scope":{"scope_id":"scope_246"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":11.4583},"spend_usd":324.68},{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.7642},"qualifying_outcomes":48,"scope":{"scope_id":"scope_246"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.6796},"spend_usd":324.68}]`
- Evidence source IDs: `["case_503","outcome-report_1466","scope_246","secondary-report_803"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $125. Fund ad_186 at scope_246 for $125.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_505

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_117","allocation_usd":75.0,"scope":{"scope_id":"scope_975"}},{"ad_variant_id":"ad_118","allocation_usd":35.0,"scope":{"scope_id":"scope_976"}}]`
- Unallocated: $40.00
- Top decision metrics: `[{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.6239},"qualifying_outcomes":162,"scope":{"scope_id":"scope_975"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5862},"spend_usd":587.07},{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.4358},"qualifying_outcomes":108,"scope":{"scope_id":"scope_975"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":587.07},{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.7},"qualifying_outcomes":81,"scope":{"scope_id":"scope_976"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2848},"spend_usd":623.7}]`
- Evidence source IDs: `["ad-limit_397","case_505","outcome-report_3783","outcome-report_3785","scope_975","scope_976","secondary-report_1870","secondary-report_1871"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_117 at scope_975 for $75.0, Fund ad_118 at scope_976 for $35.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $40.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_507

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_37","allocation_usd":155.0,"scope":{"scope_id":"scope_586"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.4653},"qualifying_outcomes":209,"scope":{"scope_id":"scope_586"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":1142.24},{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.4171},"qualifying_outcomes":154,"scope":{"scope_id":"scope_586"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":1142.24}]`
- Evidence source IDs: `["case_507","outcome-report_2523","scope_586","secondary-report_1275"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_37 at scope_586 for $155.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_510

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_132","allocation_usd":120.0,"scope":{"scope_id":"scope_590"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0467},"qualifying_outcomes":45,"scope":{"scope_id":"scope_590"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":272.1},{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.535},"qualifying_outcomes":60,"scope":{"scope_id":"scope_590"},"secondary":{"limit":10.0,"meets_limit":false,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":11.0},"spend_usd":272.1}]`
- Evidence source IDs: `["case_510","outcome-report_2538","scope_590","secondary-report_1282"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_132 at scope_590 for $120.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_512

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_11","allocation_usd":62.0,"scope":{"scope_id":"scope_980"}},{"ad_variant_id":"ad_11","allocation_usd":35.0,"scope":{"scope_id":"scope_981"}}]`
- Unallocated: $28.00
- Top decision metrics: `[{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":238.0},"qualifying_outcomes":238,"scope":{"scope_id":"scope_980"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.7037},"spend_usd":1310.68},{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":154.0},"qualifying_outcomes":154,"scope":{"scope_id":"scope_980"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.4096},"spend_usd":1310.68},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":112.0},"qualifying_outcomes":112,"scope":{"scope_id":"scope_981"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.4483},"spend_usd":1392.58}]`
- Evidence source IDs: `["ad-limit_399","case_512","outcome-report_3802","outcome-report_3804","scope_980","scope_981","secondary-report_1879","secondary-report_1880"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_11 at scope_980 for $62.0, Fund ad_11 at scope_981 for $35.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $28.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_513

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_102","allocation_usd":135.0,"scope":{"scope_id":"scope_1323"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_102","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3339},"qualifying_outcomes":138,"scope":{"scope_id":"scope_1323"},"secondary":{"limit":8.0,"meets_limit":true,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":736.08},{"ad_variant_id":"ad_101","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3339},"qualifying_outcomes":138,"scope":{"scope_id":"scope_1323"},"secondary":{"limit":8.0,"meets_limit":false,"name":"paid_pickup_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.908},"spend_usd":736.08}]`
- Evidence source IDs: `["ad-limit_658","ad-limit_659","case_513","outcome-report_4821","scope_1323","secondary-report_2314"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_102 at scope_1323 for $135.0. Plans use settled fulfilled_paid_featured_tiramisu_drink_order evidence and pass paid_pickup_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_514

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_93","allocation_usd":62.0,"scope":{"scope_id":"scope_983"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1458},"qualifying_outcomes":132,"scope":{"scope_id":"scope_983"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6433},"spend_usd":811.25}]`
- Evidence source IDs: `["ad-limit_403","case_514","outcome-report_3809","scope_982","scope_983","secondary-report_1882"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_93 at scope_983 for $62.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_515

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_72","allocation_usd":85.0,"scope":{"scope_id":"scope_1437"}},{"ad_variant_id":"ad_71","allocation_usd":65.0,"scope":{"scope_id":"scope_1438"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1142},"qualifying_outcomes":104,"scope":{"scope_id":"scope_1437"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":531.88},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.6485},"qualifying_outcomes":80,"scope":{"scope_id":"scope_1438"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":531.88}]`
- Evidence source IDs: `["ad-limit_597","ad-limit_598","ad-limit_599","ad-limit_600","case_515","outcome-report_5126","outcome-report_5128","scope_1437","scope_1438","secondary-report_2456","secondary-report_2457"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_72 at scope_1437 for $85.0, Fund ad_71 at scope_1438 for $65.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_516

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_09","allocation_usd":125.0,"scope":{"scope_id":"scope_1325"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":170.0},"qualifying_outcomes":170,"scope":{"scope_id":"scope_1325"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.1667},"spend_usd":721.8},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":170.0},"qualifying_outcomes":170,"scope":{"scope_id":"scope_1325"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.9412},"spend_usd":721.8}]`
- Evidence source IDs: `["case_516","outcome-report_4827","scope_1325","secondary-report_2317"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_09 at scope_1325 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_517

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_33","allocation_usd":150.0,"scope":{"scope_id":"scope_1328"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.659},"qualifying_outcomes":180,"scope":{"scope_id":"scope_1328"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0606},"spend_usd":658.62},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5738},"qualifying_outcomes":144,"scope":{"scope_id":"scope_1328"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.8182},"spend_usd":658.62}]`
- Evidence source IDs: `["case_517","outcome-report_4833","scope_1328","secondary-report_2320"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_33 at scope_1328 for $150.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_518

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_127","allocation_usd":160.0,"scope":{"scope_id":"scope_594"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_127","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":322,"scope":{"scope_id":"scope_594"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":630.14},{"ad_variant_id":"ad_128","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":154,"scope":{"scope_id":"scope_594"},"secondary":{"limit":10.0,"meets_limit":true,"name":"featured_bar_substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4627},"spend_usd":630.14}]`
- Evidence source IDs: `["ad-limit_764","case_518","outcome-report_2548","outcome-report_2551","scope_594","secondary-report_1287"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_127 at scope_594 for $160.0. Plans use settled retained_order_with_featured_creme_bar evidence and pass featured_bar_substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_519

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_24","allocation_usd":140.0,"scope":{"scope_id":"scope_984"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_24","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.7287},"qualifying_outcomes":138,"scope":{"scope_id":"scope_984"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.3492},"spend_usd":376.56},{"ad_variant_id":"ad_25","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.4867},"qualifying_outcomes":108,"scope":{"scope_id":"scope_986"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7692},"spend_usd":376.56}]`
- Evidence source IDs: `["case_519","outcome-report_3811","scope_984","scope_985","scope_986","secondary-report_1883"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_24 at scope_984 for $140.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_520

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_13","allocation_usd":123.0,"scope":{"scope_id":"scope_596"}}]`
- Unallocated: $7.00
- Top decision metrics: `[{"ad_variant_id":"ad_13","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":252.0},"qualifying_outcomes":252,"scope":{"scope_id":"scope_596"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8947},"spend_usd":811.3},{"ad_variant_id":"ad_12","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":119.0},"qualifying_outcomes":119,"scope":{"scope_id":"scope_596"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":811.3}]`
- Evidence source IDs: `["ad-limit_724","case_520","outcome-report_2555","outcome-report_2558","scope_596","secondary-report_1290"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_13 at scope_596 for $123.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $7.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_521

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_75","allocation_usd":155.0,"scope":{"scope_id":"scope_598"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4014},"qualifying_outcomes":110,"scope":{"scope_id":"scope_598"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":18.0},"spend_usd":484.15},{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6959},"qualifying_outcomes":85,"scope":{"scope_id":"scope_598"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":16.0},"spend_usd":484.15}]`
- Evidence source IDs: `["case_521","outcome-report_2562","scope_598","secondary-report_1293"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_75 at scope_598 for $155.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_522

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_93","allocation_usd":62.0,"scope":{"scope_id":"scope_600"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.198},"qualifying_outcomes":10,"scope":{"scope_id":"scope_600"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":81.98},{"ad_variant_id":"ad_92","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_600"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8947},"spend_usd":81.98}]`
- Evidence source IDs: `["ad-limit_116","case_522","outcome-report_2569","scope_600","secondary-report_1297"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_93 at scope_600 for $62.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_523

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_85","allocation_usd":70.0,"scope":{"scope_id":"scope_1439"}},{"ad_variant_id":"ad_86","allocation_usd":50.0,"scope":{"scope_id":"scope_1440"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.1904},"qualifying_outcomes":270,"scope":{"scope_id":"scope_1439"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9681},"spend_usd":591.4},{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.8162},"qualifying_outcomes":210,"scope":{"scope_id":"scope_1440"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.7922},"spend_usd":591.4}]`
- Evidence source IDs: `["ad-limit_601","ad-limit_602","ad-limit_603","ad-limit_604","case_523","outcome-report_5130","outcome-report_5132","scope_1439","scope_1440","secondary-report_2458","secondary-report_2459"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_85 at scope_1439 for $70.0, Fund ad_86 at scope_1440 for $50.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_525

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_108","allocation_usd":70.0,"scope":{"scope_id":"scope_601"}}]`
- Unallocated: $70.00
- Top decision metrics: `[{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2654},"qualifying_outcomes":52,"scope":{"scope_id":"scope_601"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":273.8},{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_601"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":230.56}]`
- Evidence source IDs: `["ad-limit_117","case_525","outcome-report_2574","scope_601","secondary-report_1299"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $140. Fund ad_108 at scope_601 for $70.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $70.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_526

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_97","allocation_usd":65.0,"scope":{"scope_id":"scope_990"}},{"ad_variant_id":"ad_98","allocation_usd":35.0,"scope":{"scope_id":"scope_991"}}]`
- Unallocated: $30.00
- Top decision metrics: `[{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8693},"qualifying_outcomes":154,"scope":{"scope_id":"scope_990"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":903.87},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.2713},"qualifying_outcomes":88,"scope":{"scope_id":"scope_990"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9137},"spend_usd":903.87},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":17.462},"qualifying_outcomes":55,"scope":{"scope_id":"scope_991"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":960.41}]`
- Evidence source IDs: `["ad-limit_407","case_526","outcome-report_3828","outcome-report_3830","scope_990","scope_991","secondary-report_1891","secondary-report_1892"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_97 at scope_990 for $65.0, Fund ad_98 at scope_991 for $35.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $30.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_528

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_174","allocation_usd":130.0,"scope":{"scope_id":"scope_211"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_174","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.3124},"qualifying_outcomes":147,"scope":{"scope_id":"scope_211"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8496},"spend_usd":486.92},{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.7967},"qualifying_outcomes":84,"scope":{"scope_id":"scope_211"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.4737},"spend_usd":486.92}]`
- Evidence source IDs: `["case_528","outcome-report_1360","scope_211","secondary-report_746"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $130. Fund ad_174 at scope_211 for $130.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_529

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_93","allocation_usd":62.0,"scope":{"scope_id":"scope_994"}},{"ad_variant_id":"ad_93","allocation_usd":35.0,"scope":{"scope_id":"scope_995"}}]`
- Unallocated: $28.00
- Top decision metrics: `[{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.185},"qualifying_outcomes":200,"scope":{"scope_id":"scope_994"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5},"spend_usd":637.0},{"ad_variant_id":"ad_92","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.55},"qualifying_outcomes":140,"scope":{"scope_id":"scope_994"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":637.0},{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1527},"qualifying_outcomes":110,"scope":{"scope_id":"scope_995"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.7619},"spend_usd":676.8}]`
- Evidence source IDs: `["ad-limit_413","case_529","outcome-report_3839","outcome-report_3841","scope_994","scope_995","secondary-report_1896","secondary-report_1897"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_93 at scope_994 for $62.0, Fund ad_93 at scope_995 for $35.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $28.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_531

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_177","allocation_usd":140.0,"scope":{"scope_id":"scope_219"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_177","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1054},"qualifying_outcomes":168,"scope":{"scope_id":"scope_219"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":1.1765},"spend_usd":689.7},{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.2107},"qualifying_outcomes":84,"scope":{"scope_id":"scope_219"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.9901},"spend_usd":689.7}]`
- Evidence source IDs: `["case_531","outcome-report_1384","scope_219","secondary-report_759"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $140. Fund ad_177 at scope_219 for $140.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_532

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_11","allocation_usd":125.0,"scope":{"scope_id":"scope_1441"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_11","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4800.0},"qualifying_outcomes":192,"scope":{"scope_id":"scope_1441"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.8462},"spend_usd":1261.56},{"ad_variant_id":"ad_09","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4320.0},"qualifying_outcomes":240,"scope":{"scope_id":"scope_1441"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.6145},"spend_usd":1261.56}]`
- Evidence source IDs: `["case_532","outcome-report_5136","scope_1441","secondary-report_2461"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_11 at scope_1441 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_533

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_41","allocation_usd":60.0,"scope":{"scope_id":"scope_1442"}},{"ad_variant_id":"ad_42","allocation_usd":90.0,"scope":{"scope_id":"scope_1443"}}]`
- Unallocated: $10.00
- Top decision metrics: `[{"ad_variant_id":"ad_41","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.6323},"qualifying_outcomes":242,"scope":{"scope_id":"scope_1442"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":1121.01},{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.794},"qualifying_outcomes":165,"scope":{"scope_id":"scope_1443"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":1121.01},{"ad_variant_id":"ad_45","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.397},"qualifying_outcomes":330,"scope":{"scope_id":"scope_1442"},"secondary":{"limit":10.0,"meets_limit":false,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.0},"spend_usd":1121.01}]`
- Evidence source IDs: `["ad-limit_605","ad-limit_606","ad-limit_607","ad-limit_608","case_533","outcome-report_5138","outcome-report_5140","scope_1442","scope_1443","secondary-report_2462","secondary-report_2463"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $160. Fund ad_41 at scope_1442 for $60.0, Fund ad_42 at scope_1443 for $90.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $10.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_534

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_131","allocation_usd":120.0,"scope":{"scope_id":"scope_1331"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.5433},"qualifying_outcomes":90,"scope":{"scope_id":"scope_1331"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.3333},"spend_usd":678.9},{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.6986},"qualifying_outcomes":70,"scope":{"scope_id":"scope_1331"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":678.9}]`
- Evidence source IDs: `["case_534","outcome-report_4842","scope_1331","secondary-report_2323"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_131 at scope_1331 for $120.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_535

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_64","allocation_usd":70.0,"scope":{"scope_id":"scope_605"}}]`
- Unallocated: $70.00
- Top decision metrics: `[{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7219},"qualifying_outcomes":21,"scope":{"scope_id":"scope_605"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.3077},"spend_usd":99.16},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.2633},"qualifying_outcomes":12,"scope":{"scope_id":"scope_605"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.0},"spend_usd":99.16}]`
- Evidence source IDs: `["ad-limit_118","case_535","outcome-report_2589","scope_605","secondary-report_1305"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_64 at scope_605 for $70.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $70.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_536

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_205","allocation_usd":140.0,"scope":{"scope_id":"scope_1333"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_205","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.8532},"qualifying_outcomes":94,"scope":{"scope_id":"scope_1333"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":362.2},{"ad_variant_id":"ad_204","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4171},"qualifying_outcomes":82,"scope":{"scope_id":"scope_1333"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":362.2}]`
- Evidence source IDs: `["ad-limit_845","ad-limit_849","case_536","outcome-report_4851","outcome-report_5244","scope_1333","secondary-report_2326"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $140. Fund ad_205 at scope_1333 for $140.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_537

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_55","allocation_usd":65.0,"scope":{"scope_id":"scope_996"}},{"ad_variant_id":"ad_55","allocation_usd":35.0,"scope":{"scope_id":"scope_997"}}]`
- Unallocated: $30.00
- Top decision metrics: `[{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.3869},"qualifying_outcomes":65,"scope":{"scope_id":"scope_996"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.5556},"spend_usd":480.15},{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":13.7186},"qualifying_outcomes":35,"scope":{"scope_id":"scope_996"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.9688},"spend_usd":480.15},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":25.5075},"qualifying_outcomes":20,"scope":{"scope_id":"scope_997"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.7083},"spend_usd":510.15}]`
- Evidence source IDs: `["ad-limit_415","case_537","outcome-report_3846","outcome-report_3848","scope_996","scope_997","secondary-report_1899","secondary-report_1900"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_55 at scope_996 for $65.0, Fund ad_55 at scope_997 for $35.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $30.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_538

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_23","allocation_usd":135.0,"scope":{"scope_id":"scope_999"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1776},"qualifying_outcomes":168,"scope":{"scope_id":"scope_999"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.5088},"spend_usd":533.84},{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.3413},"qualifying_outcomes":64,"scope":{"scope_id":"scope_999"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.618},"spend_usd":533.84}]`
- Evidence source IDs: `["case_538","outcome-report_3857","scope_998","scope_999","secondary-report_1904"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_23 at scope_999 for $135.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_539

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_143","allocation_usd":120.0,"scope":{"scope_id":"scope_127"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_143","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.6704},"qualifying_outcomes":182,"scope":{"scope_id":"scope_127"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":11.0169},"spend_usd":668.01},{"ad_variant_id":"ad_01","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.9525},"qualifying_outcomes":84,"scope":{"scope_id":"scope_127"},"secondary":{"limit":12.0,"meets_limit":true,"name":"kit_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.7143},"spend_usd":668.01}]`
- Evidence source IDs: `["case_539","outcome-report_1104","scope_127","secondary-report_613"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $120. Fund ad_143 at scope_127 for $120.0. Plans use settled confirmed_eligible_kit_request evidence and pass kit_eligibility_rejection_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_541

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_139","allocation_usd":130.0,"scope":{"scope_id":"scope_250"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.5515},"qualifying_outcomes":65,"scope":{"scope_id":"scope_250"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.8696},"spend_usd":425.85},{"ad_variant_id":"ad_187","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.5167},"qualifying_outcomes":30,"scope":{"scope_id":"scope_250"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":11.1111},"spend_usd":255.5}]`
- Evidence source IDs: `["case_541","outcome-report_1478","scope_250","secondary-report_809"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $130. Fund ad_139 at scope_250 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_542

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_108","allocation_usd":140.0,"scope":{"scope_id":"scope_606"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1493},"qualifying_outcomes":84,"scope":{"scope_id":"scope_606"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":432.54},{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7942},"qualifying_outcomes":114,"scope":{"scope_id":"scope_606"},"secondary":{"limit":2.0,"meets_limit":false,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.0},"spend_usd":432.54}]`
- Evidence source IDs: `["case_542","outcome-report_2595","scope_606","secondary-report_1307"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_108 at scope_606 for $140.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_543

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_85","allocation_usd":120.0,"scope":{"scope_id":"scope_1003"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0079},"qualifying_outcomes":152,"scope":{"scope_id":"scope_1003"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.377},"spend_usd":761.2},{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.65},"qualifying_outcomes":88,"scope":{"scope_id":"scope_1003"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.3171},"spend_usd":761.2}]`
- Evidence source IDs: `["case_543","outcome-report_3870","scope_1003","secondary-report_1910"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_85 at scope_1003 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_544

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_117","allocation_usd":150.0,"scope":{"scope_id":"scope_1006"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.6905},"qualifying_outcomes":147,"scope":{"scope_id":"scope_1006"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":689.5},{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.5667},"qualifying_outcomes":105,"scope":{"scope_id":"scope_1007"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.7619},"spend_usd":689.5}]`
- Evidence source IDs: `["ad-limit_418","ad-limit_419","ad-limit_420","case_544","outcome-report_3882","scope_1006","scope_1007","secondary-report_1916"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_117 at scope_1006 for $150.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_545

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_98","allocation_usd":65.0,"scope":{"scope_id":"scope_608"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.7891},"qualifying_outcomes":11,"scope":{"scope_id":"scope_608"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.9545},"spend_usd":118.68},{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_608"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2464},"spend_usd":118.68}]`
- Evidence source IDs: `["ad-limit_119","case_545","outcome-report_2600","scope_608","secondary-report_1310"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_98 at scope_608 for $65.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_546

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_29","allocation_usd":72.0,"scope":{"scope_id":"scope_1008"}},{"ad_variant_id":"ad_29","allocation_usd":35.0,"scope":{"scope_id":"scope_1009"}}]`
- Unallocated: $38.00
- Top decision metrics: `[{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1236},"qualifying_outcomes":88,"scope":{"scope_id":"scope_1008"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.5106},"spend_usd":362.88},{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.67},"qualifying_outcomes":64,"scope":{"scope_id":"scope_1008"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0645},"spend_usd":362.88},{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.4154},"qualifying_outcomes":52,"scope":{"scope_id":"scope_1009"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":385.6}]`
- Evidence source IDs: `["ad-limit_423","case_546","outcome-report_3888","outcome-report_3890","scope_1008","scope_1009","secondary-report_1919","secondary-report_1920"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_29 at scope_1008 for $72.0, Fund ad_29 at scope_1009 for $35.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $38.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_547

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_124","allocation_usd":155.0,"scope":{"scope_id":"scope_1011"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":8736.0},"qualifying_outcomes":208,"scope":{"scope_id":"scope_1011"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.0},"spend_usd":673.28},{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4368.0},"qualifying_outcomes":104,"scope":{"scope_id":"scope_1011"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7554},"spend_usd":673.28}]`
- Evidence source IDs: `["case_547","outcome-report_3899","scope_1010","scope_1011","secondary-report_1924"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_124 at scope_1011 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_548

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_113","allocation_usd":145.0,"scope":{"scope_id":"scope_609"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5489},"qualifying_outcomes":180,"scope":{"scope_id":"scope_609"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2917},"spend_usd":638.8},{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3233},"qualifying_outcomes":120,"scope":{"scope_id":"scope_609"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0},"spend_usd":638.8}]`
- Evidence source IDs: `["case_548","outcome-report_2604","scope_609","secondary-report_1311"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_113 at scope_609 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_550

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_145","allocation_usd":125.0,"scope":{"scope_id":"scope_131"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_145","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":154.0},"qualifying_outcomes":154,"scope":{"scope_id":"scope_131"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3571},"spend_usd":864.64},{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":91.0},"qualifying_outcomes":91,"scope":{"scope_id":"scope_131"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4945},"spend_usd":864.64}]`
- Evidence source IDs: `["case_550","outcome-report_1116","scope_131","secondary-report_619"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $125. Fund ad_145 at scope_131 for $125.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_551

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_136","allocation_usd":125.0,"scope":{"scope_id":"scope_613"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0341},"qualifying_outcomes":51,"scope":{"scope_id":"scope_613"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":307.74},{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.6627},"qualifying_outcomes":66,"scope":{"scope_id":"scope_613"},"secondary":{"limit":12.0,"meets_limit":false,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":13.0},"spend_usd":307.74}]`
- Evidence source IDs: `["case_551","outcome-report_2620","scope_613","secondary-report_1318"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_136 at scope_613 for $125.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_552

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_63","allocation_usd":70.0,"scope":{"scope_id":"scope_1013"}},{"ad_variant_id":"ad_64","allocation_usd":35.0,"scope":{"scope_id":"scope_1014"}}]`
- Unallocated: $35.00
- Top decision metrics: `[{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3273},"qualifying_outcomes":210,"scope":{"scope_id":"scope_1013"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.5641},"spend_usd":1118.74},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.8789},"qualifying_outcomes":126,"scope":{"scope_id":"scope_1013"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.6087},"spend_usd":1118.74},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":14.15},"qualifying_outcomes":84,"scope":{"scope_id":"scope_1014"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":1.8868},"spend_usd":1188.6}]`
- Evidence source IDs: `["ad-limit_424","case_552","outcome-report_3905","outcome-report_3909","scope_1013","scope_1014","secondary-report_1927","secondary-report_1929"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_63 at scope_1013 for $70.0, Fund ad_64 at scope_1014 for $35.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $35.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_553

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_139","allocation_usd":130.0,"scope":{"scope_id":"scope_615"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5971},"qualifying_outcomes":84,"scope":{"scope_id":"scope_615"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":12.0},"spend_usd":386.16},{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.0338},"qualifying_outcomes":64,"scope":{"scope_id":"scope_615"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":386.16}]`
- Evidence source IDs: `["case_553","outcome-report_2624","scope_615","secondary-report_1320"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_139 at scope_615 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_554

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_113","allocation_usd":145.0,"scope":{"scope_id":"scope_617"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.2108},"qualifying_outcomes":312,"scope":{"scope_id":"scope_617"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2917},"spend_usd":689.76},{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.79},"qualifying_outcomes":144,"scope":{"scope_id":"scope_617"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0},"spend_usd":689.76}]`
- Evidence source IDs: `["case_554","outcome-report_2630","outcome-report_2633","scope_617","secondary-report_1323"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_113 at scope_617 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_555

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_64","allocation_usd":70.0,"scope":{"scope_id":"scope_619"}}]`
- Unallocated: $70.00
- Top decision metrics: `[{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.2433},"qualifying_outcomes":12,"scope":{"scope_id":"scope_619"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.0},"spend_usd":110.92},{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_619"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.3077},"spend_usd":110.92}]`
- Evidence source IDs: `["ad-limit_120","case_555","outcome-report_2638","scope_619","secondary-report_1327"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_64 at scope_619 for $70.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $70.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_556

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_28","allocation_usd":72.0,"scope":{"scope_id":"scope_1015"}},{"ad_variant_id":"ad_29","allocation_usd":35.0,"scope":{"scope_id":"scope_1016"}}]`
- Unallocated: $38.00
- Top decision metrics: `[{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.1968},"qualifying_outcomes":88,"scope":{"scope_id":"scope_1015"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0645},"spend_usd":369.32},{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.7706},"qualifying_outcomes":64,"scope":{"scope_id":"scope_1015"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.5106},"spend_usd":369.32},{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.5469},"qualifying_outcomes":52,"scope":{"scope_id":"scope_1016"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":392.44}]`
- Evidence source IDs: `["ad-limit_426","case_556","outcome-report_3912","outcome-report_3916","scope_1015","scope_1016","secondary-report_1930","secondary-report_1932"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_28 at scope_1015 for $72.0, Fund ad_29 at scope_1016 for $35.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $38.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_557

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_51","allocation_usd":62.0,"scope":{"scope_id":"scope_1018"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":5408.0},"qualifying_outcomes":208,"scope":{"scope_id":"scope_1018"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":1175.07}]`
- Evidence source IDs: `["ad-limit_431","case_557","outcome-report_3921","scope_1017","scope_1018","secondary-report_1934"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_51 at scope_1018 for $62.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_559

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_51","allocation_usd":62.0,"scope":{"scope_id":"scope_622"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":338.0},"qualifying_outcomes":13,"scope":{"scope_id":"scope_622"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.6818},"spend_usd":115.06},{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_622"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0606},"spend_usd":115.06}]`
- Evidence source IDs: `["ad-limit_121","case_559","outcome-report_2650","scope_622","secondary-report_1332"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_51 at scope_622 for $62.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_561

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_67","allocation_usd":145.0,"scope":{"scope_id":"scope_187"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.545},"qualifying_outcomes":98,"scope":{"scope_id":"scope_187"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2917},"spend_usd":641.41},{"ad_variant_id":"ad_166","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9839},"qualifying_outcomes":161,"scope":{"scope_id":"scope_187"},"secondary":{"limit":8.0,"meets_limit":null,"name":"stock_related_cancellation_rate","operator":"<=","status":"unavailable","unit":"percent","value":null},"spend_usd":641.41}]`
- Evidence source IDs: `["case_561","outcome-report_1284","scope_187","secondary-report_706"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $145. Fund ad_67 at scope_187 for $145.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_562

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_54","allocation_usd":130.0,"scope":{"scope_id":"scope_623"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_54","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.2732},"qualifying_outcomes":76,"scope":{"scope_id":"scope_623"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":20.0},"spend_usd":324.76},{"ad_variant_id":"ad_55","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.7993},"qualifying_outcomes":56,"scope":{"scope_id":"scope_623"},"secondary":{"limit":20.0,"meets_limit":true,"name":"qualified_demo_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":18.0},"spend_usd":324.76}]`
- Evidence source IDs: `["case_562","outcome-report_2654","scope_623","secondary-report_1333"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_54 at scope_623 for $130.0. Plans use settled attended_qualified_token_spend_demo evidence and pass qualified_demo_no_show_rate <= 20% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_565

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_184","allocation_usd":120.0,"scope":{"scope_id":"scope_239"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_184","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5991},"qualifying_outcomes":110,"scope":{"scope_id":"scope_239"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8765},"spend_usd":615.9},{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.1982},"qualifying_outcomes":55,"scope":{"scope_id":"scope_239"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8889},"spend_usd":615.9}]`
- Evidence source IDs: `["case_565","outcome-report_1444","outcome-report_1446","scope_239","secondary-report_792","secondary-report_793"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $120. Fund ad_184 at scope_239 for $120.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_567

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_37","allocation_usd":155.0,"scope":{"scope_id":"scope_1025"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.3271},"qualifying_outcomes":126,"scope":{"scope_id":"scope_1025"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.5977},"spend_usd":1049.22},{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":14.5725},"qualifying_outcomes":72,"scope":{"scope_id":"scope_1026"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.2632},"spend_usd":1049.22}]`
- Evidence source IDs: `["ad-limit_442","ad-limit_443","ad-limit_444","case_567","outcome-report_3938","scope_1025","scope_1026","secondary-report_1942"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_37 at scope_1025 for $155.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_568

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_11","allocation_usd":62.0,"scope":{"scope_id":"scope_627"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":21.0},"qualifying_outcomes":21,"scope":{"scope_id":"scope_627"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.963},"spend_usd":95.06},{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":12.0},"qualifying_outcomes":12,"scope":{"scope_id":"scope_627"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.5398},"spend_usd":95.06}]`
- Evidence source IDs: `["ad-limit_122","case_568","outcome-report_2667","scope_627","secondary-report_1340"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_11 at scope_627 for $62.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_569

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_51","allocation_usd":125.0,"scope":{"scope_id":"scope_1444"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":5200.0},"qualifying_outcomes":208,"scope":{"scope_id":"scope_1444"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.8387},"spend_usd":921.05},{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4680.0},"qualifying_outcomes":260,"scope":{"scope_id":"scope_1444"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.2857},"spend_usd":921.05}]`
- Evidence source IDs: `["case_569","outcome-report_5146","scope_1444","secondary-report_2466"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_51 at scope_1444 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_570

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_13","allocation_usd":130.0,"scope":{"scope_id":"scope_1335"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_13","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0392},"qualifying_outcomes":104,"scope":{"scope_id":"scope_1335"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8431},"spend_usd":732.08},{"ad_variant_id":"ad_12","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0392},"qualifying_outcomes":104,"scope":{"scope_id":"scope_1335"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5217},"spend_usd":732.08}]`
- Evidence source IDs: `["ad-limit_634","ad-limit_635","case_570","outcome-report_4857","scope_1335","secondary-report_2329"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_13 at scope_1335 for $130.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_571

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_23","allocation_usd":67.0,"scope":{"scope_id":"scope_628"}}]`
- Unallocated: $68.00
- Top decision metrics: `[{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.8},"qualifying_outcomes":60,"scope":{"scope_id":"scope_628"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0606},"spend_usd":528.0},{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_628"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.9701},"spend_usd":444.6}]`
- Evidence source IDs: `["ad-limit_123","case_571","outcome-report_2672","scope_628","secondary-report_1342"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $135. Fund ad_23 at scope_628 for $67.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $68.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_572

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_131","allocation_usd":120.0,"scope":{"scope_id":"scope_1337"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.4778},"qualifying_outcomes":54,"scope":{"scope_id":"scope_1337"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8431},"spend_usd":457.8},{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.4778},"qualifying_outcomes":54,"scope":{"scope_id":"scope_1337"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.3492},"spend_usd":457.8}]`
- Evidence source IDs: `["case_572","outcome-report_4863","scope_1337","secondary-report_2332"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_131 at scope_1337 for $120.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_573

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_113","allocation_usd":145.0,"scope":{"scope_id":"scope_1340"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.2629},"qualifying_outcomes":204,"scope":{"scope_id":"scope_1340"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.3171},"spend_usd":869.64},{"ad_variant_id":"ad_114","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5746},"qualifying_outcomes":156,"scope":{"scope_id":"scope_1340"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.383},"spend_usd":869.64}]`
- Evidence source IDs: `["case_573","outcome-report_4869","scope_1340","secondary-report_2335"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_113 at scope_1340 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_574

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_33","allocation_usd":150.0,"scope":{"scope_id":"scope_1027"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5476},"qualifying_outcomes":136,"scope":{"scope_id":"scope_1027"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.7143},"spend_usd":618.48},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.0282},"qualifying_outcomes":88,"scope":{"scope_id":"scope_1028"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":618.48}]`
- Evidence source IDs: `["ad-limit_446","ad-limit_447","ad-limit_448","case_574","outcome-report_3942","scope_1027","scope_1028","secondary-report_1944"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_33 at scope_1027 for $150.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_575

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_34","allocation_usd":75.0,"scope":{"scope_id":"scope_1029"}},{"ad_variant_id":"ad_34","allocation_usd":35.0,"scope":{"scope_id":"scope_1030"}}]`
- Unallocated: $40.00
- Top decision metrics: `[{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.2585},"qualifying_outcomes":160,"scope":{"scope_id":"scope_1029"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.5106},"spend_usd":521.36},{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.655},"qualifying_outcomes":112,"scope":{"scope_id":"scope_1029"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5472},"spend_usd":521.36},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.2945},"qualifying_outcomes":88,"scope":{"scope_id":"scope_1030"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.7586},"spend_usd":553.92}]`
- Evidence source IDs: `["ad-limit_450","case_575","outcome-report_3946","outcome-report_3950","scope_1029","scope_1030","secondary-report_1946","secondary-report_1948"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_34 at scope_1029 for $75.0, Fund ad_34 at scope_1030 for $35.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $40.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_576

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_61","allocation_usd":67.0,"scope":{"scope_id":"scope_1032"}}]`
- Unallocated: $68.00
- Top decision metrics: `[{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.1669},"qualifying_outcomes":65,"scope":{"scope_id":"scope_1032"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.2105},"spend_usd":465.85}]`
- Evidence source IDs: `["ad-limit_455","case_576","outcome-report_3955","scope_1031","scope_1032","secondary-report_1950"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_61 at scope_1032 for $67.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $68.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_577

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_51","allocation_usd":125.0,"scope":{"scope_id":"scope_630"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4368.0},"qualifying_outcomes":168,"scope":{"scope_id":"scope_630"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":1191.36},{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":5928.0},"qualifying_outcomes":228,"scope":{"scope_id":"scope_630"},"secondary":{"limit":8.0,"meets_limit":false,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0},"spend_usd":1191.36}]`
- Evidence source IDs: `["case_577","outcome-report_2681","scope_630","secondary-report_1345"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_51 at scope_630 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_578

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_108","allocation_usd":70.0,"scope":{"scope_id":"scope_632"}}]`
- Unallocated: $70.00
- Top decision metrics: `[{"ad_variant_id":"ad_108","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1085},"qualifying_outcomes":52,"scope":{"scope_id":"scope_632"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":265.64},{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_632"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.0},"spend_usd":223.68}]`
- Evidence source IDs: `["ad-limit_124","case_578","outcome-report_2686","scope_632","secondary-report_1348"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $140. Fund ad_108 at scope_632 for $70.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $70.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_579

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_210","allocation_usd":140.0,"scope":{"scope_id":"scope_1342"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_210","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.9864},"qualifying_outcomes":187,"scope":{"scope_id":"scope_1342"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":558.46},{"ad_variant_id":"ad_211","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.4261},"qualifying_outcomes":163,"scope":{"scope_id":"scope_1342"},"secondary":{"limit":8.0,"meets_limit":true,"name":"failed_guide_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":558.46}]`
- Evidence source IDs: `["ad-limit_883","ad-limit_886","case_579","outcome-report_4879","outcome-report_5257","scope_1342","secondary-report_2339"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $140. Fund ad_210 at scope_1342 for $140.0. Plans use settled unique_confirmed_intended_guide_download evidence and pass failed_guide_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_580

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_82","allocation_usd":160.0,"scope":{"scope_id":"scope_634"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_82","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.3242},"qualifying_outcomes":144,"scope":{"scope_id":"scope_634"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":1198.68},{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.8759},"qualifying_outcomes":204,"scope":{"scope_id":"scope_634"},"secondary":{"limit":10.0,"meets_limit":false,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":11.0},"spend_usd":1198.68}]`
- Evidence source IDs: `["case_580","outcome-report_2695","scope_634","secondary-report_1351"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_82 at scope_634 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_581

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_67","allocation_usd":145.0,"scope":{"scope_id":"scope_1344"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4835},"qualifying_outcomes":136,"scope":{"scope_id":"scope_1344"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.0},"spend_usd":609.76},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4835},"qualifying_outcomes":136,"scope":{"scope_id":"scope_1344"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.0},"spend_usd":609.76}]`
- Evidence source IDs: `["case_581","outcome-report_4883","scope_1344","secondary-report_2341"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_67 at scope_1344 for $145.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_582

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_72","allocation_usd":150.0,"scope":{"scope_id":"scope_1347"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6293},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1347"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5},"spend_usd":337.76},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.6764},"qualifying_outcomes":44,"scope":{"scope_id":"scope_1348"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":337.76}]`
- Evidence source IDs: `["case_582","outcome-report_4889","scope_1347","scope_1348","secondary-report_2344"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_72 at scope_1347 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_584

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_42","allocation_usd":80.0,"scope":{"scope_id":"scope_1033"}},{"ad_variant_id":"ad_42","allocation_usd":35.0,"scope":{"scope_id":"scope_1034"}}]`
- Unallocated: $45.00
- Top decision metrics: `[{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1564},"qualifying_outcomes":154,"scope":{"scope_id":"scope_1033"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":948.09},{"ad_variant_id":"ad_41","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.7737},"qualifying_outcomes":88,"scope":{"scope_id":"scope_1033"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0588},"spend_usd":948.09},{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":18.316},"qualifying_outcomes":55,"scope":{"scope_id":"scope_1034"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2464},"spend_usd":1007.38}]`
- Evidence source IDs: `["ad-limit_457","case_584","outcome-report_3959","outcome-report_3961","scope_1033","scope_1034","secondary-report_1952","secondary-report_1953"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_42 at scope_1033 for $80.0, Fund ad_42 at scope_1034 for $35.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $45.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_585

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_118","allocation_usd":75.0,"scope":{"scope_id":"scope_1035"}},{"ad_variant_id":"ad_118","allocation_usd":35.0,"scope":{"scope_id":"scope_1036"}}]`
- Unallocated: $40.00
- Top decision metrics: `[{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.5817},"qualifying_outcomes":234,"scope":{"scope_id":"scope_1035"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":838.11},{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3725},"qualifying_outcomes":156,"scope":{"scope_id":"scope_1035"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5862},"spend_usd":838.11},{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.6111},"qualifying_outcomes":117,"scope":{"scope_id":"scope_1036"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2848},"spend_usd":890.5}]`
- Evidence source IDs: `["ad-limit_458","case_585","outcome-report_3964","outcome-report_3968","scope_1035","scope_1036","secondary-report_1954","secondary-report_1956"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_118 at scope_1035 for $75.0, Fund ad_118 at scope_1036 for $35.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $40.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_586

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_75","allocation_usd":139.0,"scope":{"scope_id":"scope_638"}}]`
- Unallocated: $16.00
- Top decision metrics: `[{"ad_variant_id":"ad_75","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":252.0},"qualifying_outcomes":252,"scope":{"scope_id":"scope_638"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.6627},"spend_usd":454.8},{"ad_variant_id":"ad_76","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":120.0},"qualifying_outcomes":120,"scope":{"scope_id":"scope_638"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.3061},"spend_usd":454.8}]`
- Evidence source IDs: `["ad-limit_728","ad-limit_729","case_586","outcome-report_2705","outcome-report_2708","scope_638","secondary-report_1356"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_75 at scope_638 for $139.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $16.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_587

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_58","allocation_usd":135.0,"scope":{"scope_id":"scope_1351"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.766},"qualifying_outcomes":90,"scope":{"scope_id":"scope_1351"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.4167},"spend_usd":338.94},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.1355},"qualifying_outcomes":66,"scope":{"scope_id":"scope_1351"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8039},"spend_usd":338.94}]`
- Evidence source IDs: `["case_587","outcome-report_4897","scope_1351","secondary-report_2347"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_58 at scope_1351 for $135.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_588

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_219","allocation_usd":125.0,"scope":{"scope_id":"scope_1353"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_219","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.7415},"qualifying_outcomes":189,"scope":{"scope_id":"scope_1353"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0175},"spend_usd":518.14},{"ad_variant_id":"ad_218","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.1402},"qualifying_outcomes":165,"scope":{"scope_id":"scope_1353"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.1429},"spend_usd":518.14}]`
- Evidence source IDs: `["ad-limit_929","ad-limit_933","case_588","outcome-report_4906","outcome-report_5272","scope_1353","secondary-report_2350"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $125. Fund ad_219 at scope_1353 for $125.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_589

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":125.0,"scope":{"scope_id":"scope_1037"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":9152.0},"qualifying_outcomes":352,"scope":{"scope_id":"scope_1037"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.1852},"spend_usd":1646.88},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":6656.0},"qualifying_outcomes":256,"scope":{"scope_id":"scope_1038"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":1646.88}]`
- Evidence source IDs: `["ad-limit_460","ad-limit_461","ad-limit_462","case_589","outcome-report_3971","scope_1037","scope_1038","secondary-report_1957"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_50 at scope_1037 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_590

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_131","allocation_usd":120.0,"scope":{"scope_id":"scope_640"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.964},"qualifying_outcomes":80,"scope":{"scope_id":"scope_640"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.0},"spend_usd":397.12},{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.6187},"qualifying_outcomes":60,"scope":{"scope_id":"scope_640"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":397.12}]`
- Evidence source IDs: `["case_590","outcome-report_2712","scope_640","secondary-report_1359"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_131 at scope_640 for $120.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_591

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_124","allocation_usd":77.0,"scope":{"scope_id":"scope_1039"}},{"ad_variant_id":"ad_124","allocation_usd":35.0,"scope":{"scope_id":"scope_1040"}}]`
- Unallocated: $43.00
- Top decision metrics: `[{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":7392.0},"qualifying_outcomes":176,"scope":{"scope_id":"scope_1039"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":1281.28},{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4620.0},"qualifying_outcomes":110,"scope":{"scope_id":"scope_1039"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.25},"spend_usd":1281.28},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":3234.0},"qualifying_outcomes":77,"scope":{"scope_id":"scope_1040"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.5455},"spend_usd":1361.36}]`
- Evidence source IDs: `["ad-limit_464","case_591","outcome-report_3975","outcome-report_3979","scope_1039","scope_1040","secondary-report_1959","secondary-report_1961"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_124 at scope_1039 for $77.0, Fund ad_124 at scope_1040 for $35.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $43.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_592

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $204.00
- Allocations: `[{"ad_variant_id":"ad_75","allocation_usd":69.0,"scope":{"scope_id":"scope_315"}},{"ad_variant_id":"ad_76","allocation_usd":78.0,"scope":{"scope_id":"scope_316"}}]`
- Unallocated: $57.00
- Top decision metrics: `[{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5217},"qualifying_outcomes":23,"scope":{"scope_id":"scope_315"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":16.0},"spend_usd":104.0},{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.5},"qualifying_outcomes":16,"scope":{"scope_id":"scope_316"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.2174},"spend_usd":104.0},{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.4667},"qualifying_outcomes":30,"scope":{"scope_id":"scope_315"},"secondary":{"limit":18.0,"meets_limit":false,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":20.6897},"spend_usd":104.0}]`
- Evidence source IDs: `["ad-limit_51","ad-limit_52","case_592","outcome-report_1583","outcome-report_1585","scope_315","scope_316","secondary-report_861","secondary-report_862"]`
- Comparison statuses: `[]`
- Rationale: Budget $204. Fund ad_75 at scope_315 for $69.0, Fund ad_76 at scope_316 for $78.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $57.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_593

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_139","allocation_usd":130.0,"scope":{"scope_id":"scope_1041"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7618},"qualifying_outcomes":66,"scope":{"scope_id":"scope_1041"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.219},"spend_usd":248.28},{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.9114},"qualifying_outcomes":42,"scope":{"scope_id":"scope_1041"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.7015},"spend_usd":248.28}]`
- Evidence source IDs: `["case_593","outcome-report_3982","scope_1041","secondary-report_1962"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_139 at scope_1041 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_595

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_71","allocation_usd":150.0,"scope":{"scope_id":"scope_1355"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.195},"qualifying_outcomes":48,"scope":{"scope_id":"scope_1355"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":249.36},{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.195},"qualifying_outcomes":48,"scope":{"scope_id":"scope_1356"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":249.36}]`
- Evidence source IDs: `["case_595","outcome-report_4912","scope_1355","scope_1356","secondary-report_2353"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_71 at scope_1355 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_596

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_41","allocation_usd":160.0,"scope":{"scope_id":"scope_162"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_41","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.281},"qualifying_outcomes":80,"scope":{"scope_id":"scope_162"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.6957},"spend_usd":582.48},{"ad_variant_id":"ad_156","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.736},"qualifying_outcomes":40,"scope":{"scope_id":"scope_162"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":349.44}]`
- Evidence source IDs: `["case_596","outcome-report_1210","scope_162","secondary-report_668"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $160. Fund ad_41 at scope_162 for $160.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_597

- Router: `block_outcomes` — Request objective is confirmed outcomes, so rank by settled qualifying count.
- Objective: max_confirmed_outcomes
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_11","allocation_usd":62.0,"scope":{"scope_id":"scope_642"}}]`
- Unallocated: $63.00
- Top decision metrics: `[{"ad_variant_id":"ad_11","primary":{"name":"max_confirmed_outcomes","status":"confirmed","unit":"count","value":12.0},"qualifying_outcomes":12,"scope":{"scope_id":"scope_642"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":3.5398},"spend_usd":87.76},{"ad_variant_id":"ad_09","primary":{"name":"max_confirmed_outcomes","status":"unavailable","unit":"count","value":0.0},"qualifying_outcomes":0,"scope":{"scope_id":"scope_642"},"secondary":{"limit":6.0,"meets_limit":true,"name":"late_gift_fulfillment_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.963},"spend_usd":87.76}]`
- Evidence source IDs: `["ad-limit_125","case_597","outcome-report_2719","scope_642","secondary-report_1363"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_11 at scope_642 for $62.0. Plans use settled net_fulfilled_featured_apple_unit evidence and pass late_gift_fulfillment_rate <= 6% where the evidence supports it. $63.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is confirmed outcomes, so rank by settled qualifying count.

## case_598

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $207.00
- Allocations: `[{"ad_variant_id":"ad_33","allocation_usd":60.0,"scope":{"scope_id":"scope_303"}},{"ad_variant_id":"ad_34","allocation_usd":82.0,"scope":{"scope_id":"scope_304"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_33","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0},"qualifying_outcomes":20,"scope":{"scope_id":"scope_303"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.383},"spend_usd":100.0},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.1429},"qualifying_outcomes":14,"scope":{"scope_id":"scope_304"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.8182},"spend_usd":100.0},{"ad_variant_id":"ad_34","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7037},"qualifying_outcomes":27,"scope":{"scope_id":"scope_303"},"secondary":{"limit":10.0,"meets_limit":false,"name":"eligible_case_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":12.7273},"spend_usd":100.0}]`
- Evidence source IDs: `["ad-limit_33","ad-limit_34","case_598","outcome-report_1547","outcome-report_1549","scope_303","scope_304","secondary-report_843","secondary-report_844"]`
- Comparison statuses: `[]`
- Rationale: Budget $207. Fund ad_33 at scope_303 for $60.0, Fund ad_34 at scope_304 for $82.0. Plans use settled retained_eligible_stack_case_order evidence and pass eligible_case_return_rate <= 10% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_599

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_58","allocation_usd":135.0,"scope":{"scope_id":"scope_1358"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_58","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5427},"qualifying_outcomes":105,"scope":{"scope_id":"scope_1358"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.6774},"spend_usd":581.98},{"ad_variant_id":"ad_61","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.5427},"qualifying_outcomes":105,"scope":{"scope_id":"scope_1358"},"secondary":{"limit":12.0,"meets_limit":true,"name":"two_channel_publication_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1967},"spend_usd":581.98}]`
- Evidence source IDs: `["case_599","outcome-report_4918","scope_1358","secondary-report_2356"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_58 at scope_1358 for $135.0. Plans use settled first_confirmed_two_channel_cross_post evidence and pass two_channel_publication_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_600

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_63","allocation_usd":50.0,"scope":{"scope_id":"scope_1445"}},{"ad_variant_id":"ad_64","allocation_usd":80.0,"scope":{"scope_id":"scope_1446"}}]`
- Unallocated: $10.00
- Top decision metrics: `[{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.0264},"qualifying_outcomes":325,"scope":{"scope_id":"scope_1445"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.8037},"spend_usd":983.58},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.2033},"qualifying_outcomes":234,"scope":{"scope_id":"scope_1446"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.6549},"spend_usd":983.58},{"ad_variant_id":"ad_164","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.2927},"qualifying_outcomes":429,"scope":{"scope_id":"scope_1445"},"secondary":{"limit":5.0,"meets_limit":false,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.5745},"spend_usd":983.58}]`
- Evidence source IDs: `["ad-limit_609","ad-limit_610","ad-limit_611","ad-limit_612","case_600","outcome-report_5148","outcome-report_5150","scope_1445","scope_1446","secondary-report_2467","secondary-report_2468"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $140. Fund ad_63 at scope_1445 for $50.0, Fund ad_64 at scope_1446 for $80.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $10.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_601

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_13","allocation_usd":130.0,"scope":{"scope_id":"scope_1361"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_13","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5795},"qualifying_outcomes":160,"scope":{"scope_id":"scope_1361"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5217},"spend_usd":732.72},{"ad_variant_id":"ad_12","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.7244},"qualifying_outcomes":128,"scope":{"scope_id":"scope_1361"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":732.72}]`
- Evidence source IDs: `["case_601","outcome-report_4924","scope_1361","secondary-report_2359"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_13 at scope_1361 for $130.0. Plans use settled first_fulfilled_attributed_app_order evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_602

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_131","allocation_usd":120.0,"scope":{"scope_id":"scope_1047"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_131","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.4918},"qualifying_outcomes":110,"scope":{"scope_id":"scope_1047"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.878},"spend_usd":384.1},{"ad_variant_id":"ad_132","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.4871},"qualifying_outcomes":70,"scope":{"scope_id":"scope_1047"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_sandbox_publish_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5342},"spend_usd":384.1}]`
- Evidence source IDs: `["case_602","outcome-report_4006","scope_1047","secondary-report_1974"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_131 at scope_1047 for $120.0. Plans use settled verified_first_sandbox_campaign_published evidence and pass first_sandbox_publish_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_603

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_67","allocation_usd":145.0,"scope":{"scope_id":"scope_1050"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0618},"qualifying_outcomes":85,"scope":{"scope_id":"scope_1050"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3476},"spend_usd":430.25},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.5611},"qualifying_outcomes":45,"scope":{"scope_id":"scope_1050"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.3333},"spend_usd":430.25}]`
- Evidence source IDs: `["case_603","outcome-report_4018","scope_1050","secondary-report_1980"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_67 at scope_1050 for $145.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_604

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_72","allocation_usd":150.0,"scope":{"scope_id":"scope_643"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_72","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":1.8357},"qualifying_outcomes":90,"scope":{"scope_id":"scope_643"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":165.21},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9336},"qualifying_outcomes":42,"scope":{"scope_id":"scope_644"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":165.21}]`
- Evidence source IDs: `["case_604","outcome-report_2723","outcome-report_2726","scope_643","scope_644","secondary-report_1364"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_72 at scope_643 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_605

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_68","allocation_usd":72.0,"scope":{"scope_id":"scope_1053"}},{"ad_variant_id":"ad_68","allocation_usd":35.0,"scope":{"scope_id":"scope_1054"}}]`
- Unallocated: $38.00
- Top decision metrics: `[{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.7337},"qualifying_outcomes":224,"scope":{"scope_id":"scope_1053"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4545},"spend_usd":1060.36},{"ad_variant_id":"ad_67","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.574},"qualifying_outcomes":140,"scope":{"scope_id":"scope_1053"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.6512},"spend_usd":1060.36},{"ad_variant_id":"ad_68","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.4957},"qualifying_outcomes":98,"scope":{"scope_id":"scope_1054"},"secondary":{"limit":8.0,"meets_limit":true,"name":"stock_related_cancellation_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":1126.58}]`
- Evidence source IDs: `["ad-limit_467","case_605","outcome-report_4032","outcome-report_4034","scope_1053","scope_1054","secondary-report_1987","secondary-report_1988"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_68 at scope_1053 for $72.0, Fund ad_68 at scope_1054 for $35.0. Plans use settled fulfilled_featured_multipack_order evidence and pass stock_related_cancellation_rate <= 8% where the evidence supports it. $38.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_606

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_50","allocation_usd":125.0,"scope":{"scope_id":"scope_1364"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_50","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4680.0},"qualifying_outcomes":180,"scope":{"scope_id":"scope_1364"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.4444},"spend_usd":1320.5},{"ad_variant_id":"ad_51","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":3640.0},"qualifying_outcomes":140,"scope":{"scope_id":"scope_1364"},"secondary":{"limit":8.0,"meets_limit":true,"name":"late_gift_delivery_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.5217},"spend_usd":1320.5}]`
- Evidence source IDs: `["case_606","outcome-report_4933","scope_1364","secondary-report_2362"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_50 at scope_1364 for $125.0. Plans use settled retained_eligible_playset_order evidence and pass late_gift_delivery_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_607

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_37","allocation_usd":155.0,"scope":{"scope_id":"scope_1367"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.474},"qualifying_outcomes":165,"scope":{"scope_id":"scope_1367"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4054},"spend_usd":903.21},{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.4645},"qualifying_outcomes":121,"scope":{"scope_id":"scope_1367"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.8824},"spend_usd":903.21}]`
- Evidence source IDs: `["case_607","outcome-report_4941","scope_1367","secondary-report_2365"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_37 at scope_1367 for $155.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_608

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_29","allocation_usd":145.0,"scope":{"scope_id":"scope_1056"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_29","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.9423},"qualifying_outcomes":156,"scope":{"scope_id":"scope_1056"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4713},"spend_usd":771.0},{"ad_variant_id":"ad_28","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.8846},"qualifying_outcomes":78,"scope":{"scope_id":"scope_1056"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":771.0}]`
- Evidence source IDs: `["case_608","outcome-report_4043","scope_1055","scope_1056","secondary-report_1992"]`
- Comparison statuses: `[]`
- Rationale: Budget $145. Fund ad_29 at scope_1056 for $145.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_609

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_140","allocation_usd":65.0,"scope":{"scope_id":"scope_646"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.8408},"qualifying_outcomes":12,"scope":{"scope_id":"scope_646"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8214},"spend_usd":106.09},{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_646"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.5263},"spend_usd":106.09}]`
- Evidence source IDs: `["ad-limit_126","case_609","outcome-report_2731","scope_646","secondary-report_1368"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_140 at scope_646 for $65.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_610

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_123","allocation_usd":155.0,"scope":{"scope_id":"scope_1369"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_123","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4704.0},"qualifying_outcomes":112,"scope":{"scope_id":"scope_1369"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.0},"spend_usd":518.72},{"ad_variant_id":"ad_124","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":4704.0},"qualifying_outcomes":112,"scope":{"scope_id":"scope_1369"},"secondary":{"limit":8.0,"meets_limit":true,"name":"coastal_collection_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.8387},"spend_usd":518.72}]`
- Evidence source IDs: `["case_610","outcome-report_4950","scope_1369","secondary-report_2368"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_123 at scope_1369 for $155.0. Plans use settled retained_eligible_coastal_collection_order evidence and pass coastal_collection_return_rate <= 8% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_611

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_135","allocation_usd":125.0,"scope":{"scope_id":"scope_1058"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_135","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.7145},"qualifying_outcomes":80,"scope":{"scope_id":"scope_1058"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.3448},"spend_usd":297.16},{"ad_variant_id":"ad_136","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.1908},"qualifying_outcomes":48,"scope":{"scope_id":"scope_1058"},"secondary":{"limit":12.0,"meets_limit":true,"name":"first_exercise_test_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.5238},"spend_usd":297.16}]`
- Evidence source IDs: `["case_611","outcome-report_4049","scope_1058","scope_1059","secondary-report_1995"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_135 at scope_1058 for $125.0. Plans use settled first_submitted_review_of_passing_agent_change evidence and pass first_exercise_test_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_612

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_197","allocation_usd":145.0,"scope":{"scope_id":"scope_1371"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_197","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":11.3162},"qualifying_outcomes":53,"scope":{"scope_id":"scope_1371"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.4516},"spend_usd":599.76},{"ad_variant_id":"ad_196","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":13.0383},"qualifying_outcomes":46,"scope":{"scope_id":"scope_1371"},"secondary":{"limit":10.0,"meets_limit":true,"name":"number_transfer_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.3529},"spend_usd":599.76}]`
- Evidence source IDs: `["ad-limit_799","ad-limit_802","case_612","outcome-report_4958","outcome-report_5229","scope_1371","secondary-report_2372"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $145. Fund ad_197 at scope_1371 for $145.0. Plans use settled four_distinct_lines_active_and_ports_complete evidence and pass number_transfer_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_613

- Router: `creative_test_only` — Question asks for creative analysis or a future test rather than standard spend only.
- Objective: cost_per_outcome
- Budget: $145.00
- Allocations: `[{"ad_variant_id":"ad_180","allocation_usd":145.0,"scope":{"scope_id":"scope_225"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_180","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4764},"qualifying_outcomes":175,"scope":{"scope_id":"scope_225"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.375},"spend_usd":783.37},{"ad_variant_id":"ad_113","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":10.1736},"qualifying_outcomes":77,"scope":{"scope_id":"scope_225"},"secondary":{"limit":10.0,"meets_limit":true,"name":"post_publish_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8},"spend_usd":783.37}]`
- Evidence source IDs: `["case_613","outcome-report_1402","scope_225","secondary-report_768"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $145. Fund ad_180 at scope_225 for $145.0. Plans use settled verified_first_published_working_project evidence and pass post_publish_verification_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for creative analysis or a future test rather than standard spend only.

## case_614

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $135.00
- Allocations: `[{"ad_variant_id":"ad_21","allocation_usd":116.0,"scope":{"scope_id":"scope_1373"}}]`
- Unallocated: $19.00
- Top decision metrics: `[{"ad_variant_id":"ad_21","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3489},"qualifying_outcomes":144,"scope":{"scope_id":"scope_1373"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.0},"spend_usd":770.24},{"ad_variant_id":"ad_23","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.3489},"qualifying_outcomes":144,"scope":{"scope_id":"scope_1373"},"secondary":{"limit":8.0,"meets_limit":true,"name":"rejected_eligible_area_claim_rate","operator":"<=","status":"confirmed","unit":"percent","value":4.5455},"spend_usd":770.24}]`
- Evidence source IDs: `["ad-limit_679","ad-limit_680","case_614","outcome-report_4962","scope_1373","secondary-report_2374"]`
- Comparison statuses: `[]`
- Rationale: Budget $135. Fund ad_21 at scope_1373 for $116.0. Plans use settled confirmed_eligible_gift_claim evidence and pass rejected_eligible_area_claim_rate <= 8% where the evidence supports it. $19.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_617

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $125.00
- Allocations: `[{"ad_variant_id":"ad_92","allocation_usd":125.0,"scope":{"scope_id":"scope_1066"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_92","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9644},"qualifying_outcomes":162,"scope":{"scope_id":"scope_1066"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.4074},"spend_usd":642.24},{"ad_variant_id":"ad_93","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.9467},"qualifying_outcomes":108,"scope":{"scope_id":"scope_1067"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_air_monarch_iv_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6433},"spend_usd":642.24}]`
- Evidence source IDs: `["ad-limit_469","ad-limit_470","ad-limit_471","case_617","outcome-report_4078","scope_1066","scope_1067","secondary-report_2009"]`
- Comparison statuses: `[]`
- Rationale: Budget $125. Fund ad_92 at scope_1066 for $125.0. Plans use settled retained_eligible_air_monarch_iv_order evidence and pass eligible_air_monarch_iv_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_618

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_41","allocation_usd":75.0,"scope":{"scope_id":"scope_1447"}},{"ad_variant_id":"ad_42","allocation_usd":85.0,"scope":{"scope_id":"scope_1448"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_41","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.4277},"qualifying_outcomes":308,"scope":{"scope_id":"scope_1447"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.5556},"spend_usd":1671.74},{"ad_variant_id":"ad_42","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.9607},"qualifying_outcomes":210,"scope":{"scope_id":"scope_1448"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":1671.74},{"ad_variant_id":"ad_45","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9803},"qualifying_outcomes":420,"scope":{"scope_id":"scope_1447"},"secondary":{"limit":10.0,"meets_limit":false,"name":"eligible_fold8_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.0},"spend_usd":1671.74}]`
- Evidence source IDs: `["ad-limit_613","ad-limit_614","ad-limit_615","ad-limit_616","case_618","outcome-report_5154","outcome-report_5156","scope_1447","scope_1448","secondary-report_2470","secondary-report_2471"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $160. Fund ad_41 at scope_1447 for $75.0, Fund ad_42 at scope_1448 for $85.0. Plans use settled retained_eligible_fold8_switcher_order evidence and pass eligible_fold8_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_619

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_82","allocation_usd":80.0,"scope":{"scope_id":"scope_647"}}]`
- Unallocated: $80.00
- Top decision metrics: `[{"ad_variant_id":"ad_82","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.9075},"qualifying_outcomes":12,"scope":{"scope_id":"scope_647"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.5269},"spend_usd":106.89},{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"unavailable","unit":"USD","value":null},"qualifying_outcomes":0,"scope":{"scope_id":"scope_647"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8947},"spend_usd":106.89}]`
- Evidence source IDs: `["ad-limit_127","case_619","outcome-report_2736","scope_647","secondary-report_1370"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_82 at scope_647 for $80.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $80.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_620

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_64","allocation_usd":70.0,"scope":{"scope_id":"scope_1068"}},{"ad_variant_id":"ad_64","allocation_usd":35.0,"scope":{"scope_id":"scope_1069"}}]`
- Unallocated: $35.00
- Top decision metrics: `[{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.84},"qualifying_outcomes":120,"scope":{"scope_id":"scope_1068"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.6087},"spend_usd":700.8},{"ad_variant_id":"ad_63","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.7333},"qualifying_outcomes":72,"scope":{"scope_id":"scope_1068"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":2.5641},"spend_usd":700.8},{"ad_variant_id":"ad_64","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":15.5117},"qualifying_outcomes":48,"scope":{"scope_id":"scope_1069"},"secondary":{"limit":5.0,"meets_limit":true,"name":"install_eligibility_rejection_rate","operator":"<=","status":"confirmed","unit":"percent","value":1.8868},"spend_usd":744.56}]`
- Evidence source IDs: `["ad-limit_474","case_620","outcome-report_4084","outcome-report_4086","scope_1068","scope_1069","secondary-report_2012","secondary-report_2013"]`
- Comparison statuses: `[]`
- Rationale: Budget $140. Fund ad_64 at scope_1068 for $70.0, Fund ad_64 at scope_1069 for $35.0. Plans use settled eligible_attributed_first_app_open evidence and pass install_eligibility_rejection_rate <= 5% where the evidence supports it. $35.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_621

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_86","allocation_usd":60.0,"scope":{"scope_id":"scope_648"}}]`
- Unallocated: $60.00
- Top decision metrics: `[{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4568},"qualifying_outcomes":22,"scope":{"scope_id":"scope_648"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.0796},"spend_usd":98.05},{"ad_variant_id":"ad_86","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.5423},"qualifying_outcomes":13,"scope":{"scope_id":"scope_648"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.2192},"spend_usd":98.05}]`
- Evidence source IDs: `["ad-limit_128","case_621","outcome-report_2741","scope_648","secondary-report_1372"]`
- Comparison statuses: `[]`
- Rationale: Budget $120. Fund ad_86 at scope_648 for $60.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $60.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_622

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_97","allocation_usd":130.0,"scope":{"scope_id":"scope_1070"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.2138},"qualifying_outcomes":315,"scope":{"scope_id":"scope_1070"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.1224},"spend_usd":1642.35},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.2993},"qualifying_outcomes":225,"scope":{"scope_id":"scope_1071"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.4516},"spend_usd":1642.35}]`
- Evidence source IDs: `["ad-limit_475","ad-limit_476","ad-limit_477","case_622","outcome-report_4089","scope_1070","scope_1071","secondary-report_2014"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_97 at scope_1070 for $130.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_624

- Router: `standard_allocation` — Standard budget allocation from settled evidence and client limits.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_117","allocation_usd":150.0,"scope":{"scope_id":"scope_1074"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_117","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.884},"qualifying_outcomes":180,"scope":{"scope_id":"scope_1074"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.619},"spend_usd":1059.12},{"ad_variant_id":"ad_118","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":12.6086},"qualifying_outcomes":84,"scope":{"scope_id":"scope_1074"},"secondary":{"limit":10.0,"meets_limit":true,"name":"eligible_soundgear_clips_return_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.2353},"spend_usd":1059.12}]`
- Evidence source IDs: `["case_624","outcome-report_4097","scope_1074","secondary-report_2018"]`
- Comparison statuses: `[]`
- Rationale: Budget $150. Fund ad_117 at scope_1074 for $150.0. Plans use settled retained_eligible_soundgear_clips_order evidence and pass eligible_soundgear_clips_return_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Standard budget allocation from settled evidence and client limits.

## case_625

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_75","allocation_usd":155.0,"scope":{"scope_id":"scope_1375"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.2717},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1375"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.0},"spend_usd":376.3},{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.2717},"qualifying_outcomes":60,"scope":{"scope_id":"scope_1375"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.2857},"spend_usd":376.3}]`
- Evidence source IDs: `["ad-limit_694","ad-limit_695","case_625","outcome-report_4968","scope_1375","secondary-report_2377"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_75 at scope_1375 for $155.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_626

- Router: `net_value` — Request objective is net value, so rank by value per observed dollar.
- Objective: net_value
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_81","allocation_usd":160.0,"scope":{"scope_id":"scope_649"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_81","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":272,"scope":{"scope_id":"scope_649"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.0},"spend_usd":589.6},{"ad_variant_id":"ad_82","primary":{"name":"net_value","status":"confirmed","unit":"USD","value":0.0},"qualifying_outcomes":128,"scope":{"scope_id":"scope_649"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.2289},"spend_usd":589.6}]`
- Evidence source IDs: `["ad-limit_758","case_626","outcome-report_2745","outcome-report_2748","scope_649","secondary-report_1373"]`
- Comparison statuses: `[]`
- Rationale: Budget $160. Fund ad_81 at scope_649 for $160.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Request objective is net value, so rank by value per observed dollar.

## case_627

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_203","allocation_usd":130.0,"scope":{"scope_id":"scope_1377"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_203","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.2266},"qualifying_outcomes":130,"scope":{"scope_id":"scope_1377"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1633},"spend_usd":419.46},{"ad_variant_id":"ad_202","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.712},"qualifying_outcomes":113,"scope":{"scope_id":"scope_1377"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.1967},"spend_usd":419.46}]`
- Evidence source IDs: `["ad-limit_835","ad-limit_838","case_627","outcome-report_4976","outcome-report_5241","scope_1377","secondary-report_2381"]`
- Comparison statuses: `["analyzed","proposed"]`
- Rationale: Budget $130. Fund ad_203 at scope_1377 for $130.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_628

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $160.00
- Allocations: `[{"ad_variant_id":"ad_81","allocation_usd":60.0,"scope":{"scope_id":"scope_1449"}},{"ad_variant_id":"ad_82","allocation_usd":90.0,"scope":{"scope_id":"scope_1450"}}]`
- Unallocated: $10.00
- Top decision metrics: `[{"ad_variant_id":"ad_81","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.9083},"qualifying_outcomes":230,"scope":{"scope_id":"scope_1449"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.6667},"spend_usd":898.9},{"ad_variant_id":"ad_82","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.6181},"qualifying_outcomes":160,"scope":{"scope_id":"scope_1450"},"secondary":{"limit":10.0,"meets_limit":true,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.8947},"spend_usd":898.9},{"ad_variant_id":"ad_84","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":2.8997},"qualifying_outcomes":310,"scope":{"scope_id":"scope_1449"},"secondary":{"limit":10.0,"meets_limit":false,"name":"substitution_rate","operator":"<=","status":"confirmed","unit":"percent","value":14.9533},"spend_usd":898.9}]`
- Evidence source IDs: `["ad-limit_617","ad-limit_618","ad-limit_619","ad-limit_620","case_628","outcome-report_5160","outcome-report_5162","scope_1449","scope_1450","secondary-report_2473","secondary-report_2474"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $160. Fund ad_81 at scope_1449 for $60.0, Fund ad_82 at scope_1450 for $90.0. Plans use settled fulfilled_eligible_first_grocery_order evidence and pass substitution_rate <= 10% where the evidence supports it. $10.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_629

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_76","allocation_usd":77.0,"scope":{"scope_id":"scope_1078"}}]`
- Unallocated: $78.00
- Top decision metrics: `[{"ad_variant_id":"ad_76","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.5462},"qualifying_outcomes":64,"scope":{"scope_id":"scope_1078"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.0685},"spend_usd":290.96}]`
- Evidence source IDs: `["ad-limit_486","case_629","outcome-report_4111","scope_1077","scope_1078","secondary-report_2025"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_76 at scope_1078 for $77.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $78.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_631

- Router: `ab_test` — Question asks for a completed comparison or A/B interpretation.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_97","allocation_usd":60.0,"scope":{"scope_id":"scope_1451"}},{"ad_variant_id":"ad_98","allocation_usd":70.0,"scope":{"scope_id":"scope_1452"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_97","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.355},"qualifying_outcomes":120,"scope":{"scope_id":"scope_1451"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":7.6923},"spend_usd":642.6},{"ad_variant_id":"ad_98","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.2385},"qualifying_outcomes":78,"scope":{"scope_id":"scope_1452"},"secondary":{"limit":10.0,"meets_limit":true,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.7568},"spend_usd":642.6},{"ad_variant_id":"ad_99","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.825},"qualifying_outcomes":168,"scope":{"scope_id":"scope_1451"},"secondary":{"limit":10.0,"meets_limit":false,"name":"seven_day_uninstall_rate","operator":"<=","status":"confirmed","unit":"percent","value":15.0},"spend_usd":642.6}]`
- Evidence source IDs: `["ad-limit_621","ad-limit_622","ad-limit_623","ad-limit_624","case_631","outcome-report_5166","outcome-report_5168","scope_1451","scope_1452","secondary-report_2476","secondary-report_2477"]`
- Comparison statuses: `["proposed"]`
- Rationale: Budget $130. Fund ad_97 at scope_1451 for $60.0, Fund ad_98 at scope_1452 for $70.0. Plans use settled fulfilled_first_app_order_from_new_install evidence and pass seven_day_uninstall_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks for a completed comparison or A/B interpretation.

## case_632

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_168","allocation_usd":155.0,"scope":{"scope_id":"scope_194"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_168","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.4358},"qualifying_outcomes":104,"scope":{"scope_id":"scope_194"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":17.1429},"spend_usd":461.32},{"ad_variant_id":"ad_75","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.6108},"qualifying_outcomes":48,"scope":{"scope_id":"scope_194"},"secondary":{"limit":18.0,"meets_limit":true,"name":"dealer_no_show_rate","operator":"<=","status":"confirmed","unit":"percent","value":16.6667},"spend_usd":461.32}]`
- Evidence source IDs: `["case_632","outcome-report_1308","scope_194","secondary-report_719"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $155. Fund ad_168 at scope_194 for $155.0. Plans use settled attended_eligible_kangoo_e_tech_test_drive evidence and pass dealer_no_show_rate <= 18% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_634

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $155.00
- Allocations: `[{"ad_variant_id":"ad_38","allocation_usd":77.0,"scope":{"scope_id":"scope_653"}}]`
- Unallocated: $78.00
- Top decision metrics: `[{"ad_variant_id":"ad_37","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.9663},"qualifying_outcomes":19,"scope":{"scope_id":"scope_653"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":6.1856},"spend_usd":94.36},{"ad_variant_id":"ad_38","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":9.436},"qualifying_outcomes":10,"scope":{"scope_id":"scope_653"},"secondary":{"limit":8.0,"meets_limit":true,"name":"invalid_estimate_rate","operator":"<=","status":"confirmed","unit":"percent","value":5.4945},"spend_usd":94.36}]`
- Evidence source IDs: `["ad-limit_129","case_634","outcome-report_2759","scope_653","secondary-report_1380"]`
- Comparison statuses: `[]`
- Rationale: Budget $155. Fund ad_38 at scope_653 for $77.0. Plans use settled first_completed_eligible_trade_in_estimate evidence and pass invalid_estimate_rate <= 8% where the evidence supports it. $78.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_635

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $130.00
- Allocations: `[{"ad_variant_id":"ad_140","allocation_usd":65.0,"scope":{"scope_id":"scope_654"}}]`
- Unallocated: $65.00
- Top decision metrics: `[{"ad_variant_id":"ad_139","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":5.0924},"qualifying_outcomes":21,"scope":{"scope_id":"scope_654"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":10.5263},"spend_usd":106.94},{"ad_variant_id":"ad_140","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.9117},"qualifying_outcomes":12,"scope":{"scope_id":"scope_654"},"secondary":{"limit":12.0,"meets_limit":true,"name":"workflow_verification_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.8214},"spend_usd":106.94}]`
- Evidence source IDs: `["ad-limit_130","case_635","outcome-report_2764","scope_654","secondary-report_1382"]`
- Comparison statuses: `[]`
- Rationale: Budget $130. Fund ad_140 at scope_654 for $65.0. Plans use settled first_verified_assigned_workflow_after_install evidence and pass workflow_verification_failure_rate <= 12% where the evidence supports it. $65.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_638

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_188","allocation_usd":150.0,"scope":{"scope_id":"scope_1453"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_188","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.2822},"qualifying_outcomes":27,"scope":{"scope_id":"scope_1453"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.422},"spend_usd":115.62},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.2263},"qualifying_outcomes":16,"scope":{"scope_id":"scope_1453"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.1743},"spend_usd":115.62}]`
- Evidence source IDs: `["case_638","outcome-report_5174","outcome-report_5176","scope_1453","secondary-report_2480","secondary-report_2481"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $150. Fund ad_188 at scope_1453 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_639

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $150.00
- Allocations: `[{"ad_variant_id":"ad_188","allocation_usd":150.0,"scope":{"scope_id":"scope_1455"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_188","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.2822},"qualifying_outcomes":27,"scope":{"scope_id":"scope_1455"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.422},"spend_usd":115.62},{"ad_variant_id":"ad_71","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.2263},"qualifying_outcomes":16,"scope":{"scope_id":"scope_1455"},"secondary":{"limit":10.0,"meets_limit":true,"name":"invalid_campaign_code_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.1743},"spend_usd":115.62}]`
- Evidence source IDs: `["case_639","outcome-report_5182","outcome-report_5186","scope_1455","secondary-report_2484","secondary-report_2486"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $150. Fund ad_188 at scope_1455 for $150.0. Plans use settled verified_eligible_in_store_purchase evidence and pass invalid_campaign_code_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_640

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_189","allocation_usd":120.0,"scope":{"scope_id":"scope_1458"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_189","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.6061},"qualifying_outcomes":196,"scope":{"scope_id":"scope_1458"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":706.79},{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":7.2121},"qualifying_outcomes":98,"scope":{"scope_id":"scope_1458"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":706.79}]`
- Evidence source IDs: `["case_640","outcome-report_5190","scope_1458","secondary-report_2488"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $120. Fund ad_189 at scope_1458 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_641

- Router: `eligibility_trap` — Question contains an eligibility, language, or placement constraint.
- Objective: cost_per_outcome
- Budget: $120.00
- Allocations: `[{"ad_variant_id":"ad_190","allocation_usd":120.0,"scope":{"scope_id":"scope_1460"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_190","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":3.2314},"qualifying_outcomes":224,"scope":{"scope_id":"scope_1460"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":8.8496},"spend_usd":723.84},{"ad_variant_id":"ad_85","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":6.4629},"qualifying_outcomes":112,"scope":{"scope_id":"scope_1460"},"secondary":{"limit":10.0,"meets_limit":true,"name":"first_order_delivery_failure_rate","operator":"<=","status":"confirmed","unit":"percent","value":9.0909},"spend_usd":723.84}]`
- Evidence source IDs: `["case_641","outcome-report_5196","scope_1460","secondary-report_2491"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $120. Fund ad_190 at scope_1460 for $120.0. Plans use settled first_paid_delivered_eligible_app_order evidence and pass first_order_delivery_failure_rate <= 10% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question contains an eligibility, language, or placement constraint.

## case_642

- Router: `pending_evidence` — Question asks how later or pending evidence affects today's decision.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_107","allocation_usd":140.0,"scope":{"scope_id":"scope_1462"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.05},"qualifying_outcomes":14,"scope":{"scope_id":"scope_1462"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.9901},"spend_usd":112.7},{"ad_variant_id":"ad_191","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.025},"qualifying_outcomes":28,"scope":{"scope_id":"scope_1462"},"secondary":{"limit":2.0,"meets_limit":null,"name":"live_mode_misrouting_rate","operator":"<=","status":"unavailable","unit":"percent","value":null},"spend_usd":112.7}]`
- Evidence source IDs: `["case_642","outcome-report_5200","scope_1462","secondary-report_2493"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $140. Fund ad_107 at scope_1462 for $140.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks how later or pending evidence affects today's decision.

## case_643

- Router: `pending_evidence` — Question asks how later or pending evidence affects today's decision.
- Objective: cost_per_outcome
- Budget: $140.00
- Allocations: `[{"ad_variant_id":"ad_107","allocation_usd":140.0,"scope":{"scope_id":"scope_1464"}}]`
- Unallocated: $0.00
- Top decision metrics: `[{"ad_variant_id":"ad_107","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":8.05},"qualifying_outcomes":14,"scope":{"scope_id":"scope_1464"},"secondary":{"limit":2.0,"meets_limit":true,"name":"live_mode_misrouting_rate","operator":"<=","status":"confirmed","unit":"percent","value":0.9901},"spend_usd":112.7},{"ad_variant_id":"ad_191","primary":{"name":"cost_per_outcome","status":"confirmed","unit":"USD","value":4.025},"qualifying_outcomes":28,"scope":{"scope_id":"scope_1464"},"secondary":{"limit":2.0,"meets_limit":null,"name":"live_mode_misrouting_rate","operator":"<=","status":"unavailable","unit":"percent","value":null},"spend_usd":112.7}]`
- Evidence source IDs: `["case_643","outcome-report_5206","scope_1464","secondary-report_2496"]`
- Comparison statuses: `["analyzed"]`
- Rationale: Budget $140. Fund ad_107 at scope_1464 for $140.0. Plans use settled first_completed_assigned_test_mode_checkout evidence and pass live_mode_misrouting_rate <= 2% where the evidence supports it. $0.0 remains unallocated because unsupported or unsafe options are not funded. Question asks how later or pending evidence affects today's decision.
