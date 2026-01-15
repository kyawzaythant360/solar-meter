fn-ems-dev-web-watch-energy-chart

WHERE del_flg = 0

product_id (PK)
data_create_date
generated_energy
bought_energy
sold_energy
generated_energy_total
del_flg
created_by
created_at
updated_by
updated_at

/facilities/12/energy?filter=hourly
/facilities/12/energy?filter=daily
/facilities/12/energy?filter=monthly&from=2026-01-01&to=2026-01-31

Frontend (Apex Line Chart)
   |
   |  GET /facilities/{id}/energy?filter=hourly|daily|monthly
   |
API Gateway
   |
Lambda Function
(fn-ems-dev-web-watch-energy-chart)
   |
Database (energy table)

{
  "labels": [
    "2026-01-01T00:00:00",
    "2026-01-02T00:00:00"
  ],
  "series": {
    "generated": [120, 135],
    "bought": [40, 30],
    "sold": [20, 25],
    "total": [160, 165]
  }
}

const options = {
  chart: { type: "line" },
  xaxis: {
    categories: response.labels
  },
  series: [
    { name: "Generated", data: response.series.generated },
    { name: "Bought", data: response.series.bought },
    { name: "Sold", data: response.series.sold },
    { name: "Total", data: response.series.total }
  ]
};

