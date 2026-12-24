-- depends_on: {{ ref('wait_4') }}
select 5 as order_id, cast(null as integer) as customer_id
