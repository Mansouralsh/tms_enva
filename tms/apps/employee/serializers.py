# الاستعلام المناسب :

# SELECT 
#     ct.client_transaction_id AS transaction_id,
#     c.client_name,
#     t.transaction_name,
#     w.workflow_name,
#     tp.step_name,
#     tp.sequence,
#     os.type AS department
# FROM 
#     ClientTransaction ct
#     JOIN client c ON ct.client_id = c.client_id
#     JOIN Transaction t ON ct.transaction_id = t.transaction_id
#     -- التصحيح هنا: استخدم `w.transaction_id_id` بدلًا من `w.transaction_id`
#     JOIN Workflow w ON t.transaction_id = w.transaction_id_id
#     JOIN TransactionPath tp ON w.workflow_id = tp.workflow_id_id
#     LEFT JOIN OrganizationStructure os ON tp.organization_structure_id_id = os.structure_id
# WHERE 
#     ct.client_transaction_id = 1 
# LIMIT 0, 25;