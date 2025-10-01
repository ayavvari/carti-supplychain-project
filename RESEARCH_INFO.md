# Research Background

This document summarises key concepts and evidence that informed the
design of the supply chain optimisation prototype.  The goal was to
connect patient‑flow forecasts with inventory usage and cost data,
apply predictive analytics for demand planning and ROI analysis, and
guide strategic sourcing decisions for healthcare providers such as
CARTI.

## Supply Chain Integration

Healthcare organisations often store data across multiple systems –
electronic health records (EHRs), enterprise resource planning (ERP),
customer relationship management (CRM) tools and specialised supply
chain applications.  Consolidating these sources is essential to
provide end‑to‑end visibility.  By linking clinical encounters to
supply consumption and cost records, analysts can see how each
procedure drives inventory use and expenditure and identify
opportunities to reduce waste.  Research on healthcare supply chains
highlights that linking procurement and consumption data helps
organisations right‑size inventory, reduce unnecessary items and free
up capital previously tied up in overstock【12†L323-L332】.

## Predictive Analytics for Demand Planning

Historical data on patient volumes and inventory consumption can be
modelled to forecast future demand.  Time‑series forecasting and
regression techniques enable organisations to anticipate surges in
treatments and order supplies accordingly.  Studies of hospital supply
chains show that accurate demand forecasting reduces stockouts and
excess inventory; some systems reported a 30 % reduction in
overstock and a 25 % decrease in stockouts after implementing
predictive models【24†L11-L16】.  Anticipating demand helps
procurement teams avoid last‑minute orders that carry premium costs
and ensures that critical supplies are available when needed【3†L61-L68】.

## ROI and Strategic Sourcing

Integrating revenue, cost and payer data allows providers to compute
return on investment (ROI) by service line, provider or payer.  This
analysis reveals which combinations deliver the greatest value and
where margins are thin.  For example, high‑volume services with
favourable reimbursement may yield strong ROI, whereas low‑volume or
high‑cost services may struggle to break even.  Supply costs play a
significant role in these margins; identifying overpriced or
under‑utilised supplies can improve profitability.  Research notes
that negotiating better supplier contracts for high‑volume items and
switching to cost‑effective alternatives can improve margins
considerably【8†L238-L246】.  Payer mix analysis can also guide
contract negotiations, focusing on insurers that reimburse fairly
relative to the cost of care【8†L252-L259】.

## Cloud Architecture and Deployment

The prototype design adopts a cloud‑native architecture on Microsoft
Azure.  Data ingestion uses Azure Data Factory or Python scripts to
populate Azure SQL Database from ERP, EHR and CRM sources.  Machine
learning models are trained and deployed using Azure Machine Learning
services, and Power BI dashboards provide interactive reporting.  This
architecture reflects best‑practice reference patterns for AI‑driven
predictive ordering in supply chains【25†L73-L82】.  A REST API layer
exposes forecast results and summary metrics to other applications,
facilitating integration with existing operational systems.

## Summary

Combining supply usage data with clinical and financial information
creates a robust foundation for strategic supply chain management.  By
forecasting patient volumes and supply demand, healthcare providers
avoid stockouts and excess inventory.  ROI analysis reveals which
payers, providers and service lines deliver the most value, guiding
resource allocation and sourcing strategies.  Cloud platforms enable
scalable and secure deployment, while REST APIs ensure analytics can
be consumed programmatically across the organisation.