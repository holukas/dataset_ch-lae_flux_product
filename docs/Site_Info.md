# Site information

CH-LAE (Lägeren) is a managed mixed deciduous mountain forest on the south-facing
slope of the Lägern, north-west of Zurich. The Lägern is part of the Jura mountain
range, which is the northern boundary of the Swiss Plateau
[@etzold_carbon_2011]. The stand is diverse in species, diameter class and tree
age, and has a complex canopy structure
[@etzold_carbon_2011; @shekhar_contrasting_2024]. Eddy covariance measurements
started on **30 March 2004** and continue. This is the date of the first raw file in
the setup table of the [Yearly Notes](Yearly_Notes.md).

The sources of this page are the
[Swiss FluxNet site page for CH-LAE](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/)
and two published site descriptions, @etzold_carbon_2011 and
@shekhar_contrasting_2024. The page gives the source of each value. Where sources
disagree, the page gives both values. [Yearly Notes](Yearly_Notes.md) lists the eddy
covariance setup (sonic anemometer, gas analysers, sensor separations and the setup
periods of the flux runs) for each year. [Overview](Overview.md) describes the
dataset.

![The CH-LAE tower in December 2019. The instrument platform with the eddy covariance system and the meteorological sensors is above a leafless deciduous canopy with scattered conifers. The Swiss Plateau below is under fog. Photo: Markus Staudinger, Grassland Sciences Group, ETH Zurich](images/CH-LAE_2019_tower_byMarkusStaudinger_1620x1080.jpg){#fig-site-tower}

## Location and terrain

: Site identification and position. Coordinates, elevation and IGBP class are
from the Swiss FluxNet site page. Slope, region and altitudinal zone are from
@etzold_carbon_2011. {#tbl-site-location}

| property | value |
|---|---|
| site code | CH-LAE |
| FLUXNET ID | CH-Lae |
| site name | Lägeren, Canton of Aargau, Switzerland |
| municipality | Wettingen, canton Aargau |
| locality | Zindlen |
| latitude | 47°28'42.0" N (47.478333) |
| longitude | 8°21'51.8" E (8.364389) |
| elevation | 689 m a.s.l. |
| IGBP class | Mixed forest (MF) |
| geographical region | Swiss Jura |
| altitudinal zone | montane |
| slope | 27°, south-facing |

Reported slopes differ in value and unit:

- @etzold_carbon_2011: **27°** for the flux site.
- [LWF plot page](https://lwf.wsl.ch/en/flaechen/laegeren/): a mean slope of
  **37 %**, about 20°.

The two values describe different areas (the flux footprint and a 1.34 ha
inventory plot), so they do not conflict. Do not read 37 % as 37°.

Of all site properties, the slope has the largest effect on the flux measurement.
Advection on the slope makes a measurable contribution to the carbon budget. The
site is a study case for that term [@etzold_contribution_2010]. The constant
friction-velocity threshold of 0.3 m s^-1^ comes from the same study, and later
studies of this site applied it [@shekhar_contrasting_2024].
[Level 3.3](L3.3.md) documents the thresholds of this dataset.

::: {.callout-note title="Published positions differ from the values above"}

The position in @tbl-site-location is the correct one. Some published
descriptions of the site give slightly different values. They give
**682 m a.s.l.** instead of 689 m [@etzold_carbon_2011; @shekhar_contrasting_2024],
and coordinates about 50 m away, 47°28'40.8" N, 8°21'55.2" E [@etzold_carbon_2011].
The text of the Swiss FluxNet page gives 800 m a.s.l. This is the elevation of the
mountain, not of the tower. Use the values in the table.

:::

The tower position on a map:
[OpenStreetMap](https://www.openstreetmap.org/?mlat=47.478333&mlon=8.364389#map=15/47.478333/8.364389)
· [Swiss national map (swisstopo)](https://map.geo.admin.ch/?swisssearch=47.478333,8.364389)
· [Google Maps](https://www.google.com/maps/search/?api=1&query=47.478333,8.364389).
The swisstopo map shows the relief and the forest cover, so it also shows the slope
and the extent of the stand.

![The view from the top of the tower on 17 April 2014, over the canopy to the Swiss Plateau. Snow-covered mountains are on the horizon. The stand is in early leaf flush: the broadleaves are light green against the dark conifers. In the foreground are instrument booms of the tower, among them a cup anemometer and a shielded temperature and humidity sensor.](images/CH-LAE_2014_2014-04-17_panorama_IMAG0013-14.jpg){#fig-site-panorama}

### The tower

The tower is **47 m** tall and belongs to WSL. WSL describes the tower on its
[Zindlen measurement tower page](https://www.wsl.ch/de/ueber-die-wsl/versuchsanlagen-und-labors/flaechen-im-wald/messturm-laegeren-zindlen/).
The first tower was built under the Swiss National Research Programme **NFP 14+**.
**Storm Lothar** damaged it in December 1999, and it was replaced. The eddy
covariance measurements of this dataset started in 2004 on the replacement tower.
Thus no part of the record spans the rebuild.

The tower carries instruments of several groups, so more than one measurement of
the same quantity exists at this site (see
[Monitoring programmes and networks](#monitoring-programmes-and-networks)).
Physical access to the tower needs authorisation from the WSL safety officer.

The instruments of this dataset are at the 47 m level. The meteorological products
use NABEL sensors as co-located references. These NABEL sensors are recorded at 49 m.

**The published measurement heights are different.**

| source | tower | measurement height | displacement height |
|---|---|---|---|
| this dataset ([setup table](Yearly_Notes.md#setup-ec)) | 47 m | 47 m above the base of the tower | |
| Eugster et al. [-@eugster_methodical_2007] | 49 m | 59 m above the local ground, on a boom to the south-west | 18 m (z - d = 30 m) |
| Sturm et al. [-@sturm_eddy_2012] | 47 m | not given | 18 m, from Eugster et al. (2007) |

: Measurement height of the eddy covariance system in three sources. {#tbl-site-heights}

The 59 m probably includes the drop of the slope below the end of the boom. No
source gives the height of the ground below the boom. This dataset uses 47 m for
all periods.

## Climate

Published long-term means for the site differ, because they cover different
periods and use different measurements. The table gives all of them.

: Long-term air temperature and precipitation means, with the period and source
of each. {#tbl-site-climate-means}

| period | mean annual air temperature | mean annual precipitation | source |
|---|---|---|---|
| 1989-2009 | 7.4 °C | 1000 mm | @etzold_carbon_2011, from MeteoSwiss |
| 2004-2020 | 8.67 °C | 801 mm | @shekhar_contrasting_2024 |
| 2005-2020 | 8.6 °C | not given | Swiss FluxNet site page |

The temperature means agree with warming. The Swiss FluxNet page reports 7.8 °C
for 2005-2012 and 9.4 °C for 2013-2020. The difference between the two halves of
that period is 1.6 °C. The two precipitation figures are **not** directly
comparable, because they cover different years and come from different gauges. If
you quote one of them as the site value, state which one it is.

::: {.callout-warning title="To do: recompute the climate figures from this dataset"}

Each climate value on this page (the means above, the extremes below and the
growing-season conditions) comes from an external source or a published study.
The period of each value ends before the end of this dataset. The values are to be
recomputed over the full period of the products on this site: air temperature
from [`02_METEO_TA`](Meteo_Data_TA.md), precipitation from
[`08_METEO_PREC`](Meteo_Data_PREC.md), vapour pressure deficit from
[`07_METEO_VPD`](Meteo_Data_VPD.md) and soil water content from
[`09_METEO_SWC`](Meteo_Data_SWC.md). The recomputed values will cite
**this dataset** as their source and will state their own period.

The tables will then hold **only** the numbers of this dataset, and the published
values will be removed. The page will continue to cite the papers, so a reader can
still trace a figure from one of them to its source.

:::

: Temperature extremes reported on the Swiss FluxNet site page for 2005-2020.
{#tbl-site-climate-extremes}

| property | value |
|---|---|
| highest recorded temperature | 33.5 °C (25 July 2019) |
| lowest recorded temperature | -17.2 °C (7 February 2012) |

A change of sensor and acquisition in January 2016 affects the air temperature
record of the site. [Air temperature](Meteo_Data_TA.md) explains the effect of this
change when early and late years are compared. [Precipitation](Meteo_Data_PREC.md)
documents the measured precipitation at the tower.

Three MeteoSwiss stations are near enough to be references. They do not all
measure the same variables.

| station | elevation | distance | variables |
|---|---|---|---|
| **Lägern** | 845 m a.s.l. | 2.5 km | no precipitation, no longwave radiation |
| **Ehrendingen** | 428 m a.s.l. | 3.8 km | precipitation only |
| **Zürich/Kloten** | 426 m a.s.l. | not given | not given |

The page of each product under [Meteorological data](Meteo_Data.md) names the
reference for that product.

### Growing season and dryness

@shekhar_contrasting_2024 describe the growing season and the water-related
conditions of the site over 2005-2022. These values help to find the climatically
unusual years of the record.

: Growing-season conditions over 2005-2022, after @shekhar_contrasting_2024. The
growing season is day of year 115-275, approximately 25 April to 2 October.
{#tbl-site-gs}

| property | value |
|---|---|
| mean soil moisture | 0.21 m^3^ m^-3^ |
| 10th percentile of soil moisture | 0.14 m^3^ m^-3^ |
| mean vapour pressure deficit | 1.1 kPa |
| 90th percentile of vapour pressure deficit | 2.1 kPa |

Days below the soil-moisture percentile were mainly in **2006, 2009, 2015 and
2018**. Days that were both soil-dry and air-dry were largely in **2015, 2018 and
2022**. In that period, 2015 had the most extreme-dryness days of all years
[@shekhar_contrasting_2024]. Soil moisture and vapour pressure deficit at the site
are negatively correlated (*r* = -0.36). The correlation is stronger than at the
subalpine site that the same study uses for comparison.

## Vegetation and stand structure

European beech (*Fagus sylvatica* L.) dominates the stand. Ash
(*Fraxinus excelsior* L.) and Norway spruce (*Picea abies* (L.) Karst.) are the
other abundant species [@etzold_carbon_2011]. The canopy composition is beech
40 %, ash 19 %, sycamore maple (*Acer pseudoplatanus* L.) 13 %, European silver
fir (*Abies alba* Mill.) 8 % and Norway spruce 4 %
[@paul-limoges_below-canopy_2017; @shekhar_contrasting_2024]. The Swiss FluxNet
site page also lists *Tilia cordata* Mill., *Quercus robur* L. and
*Ulmus glabra* Huds. as present. In spring, bear's garlic (*Allium ursinum* L.)
forms a dense understorey. It grows from about March to June
[@etzold_carbon_2011; @shekhar_contrasting_2024].

: Stand characteristics. {#tbl-site-stand}

| property | value | source |
|---|---|---|
| mean height of dominant trees | 30.6 m | @etzold_carbon_2011; Swiss FluxNet |
| top-height diameter | 72.18 cm (quadratic mean of the 100 thickest trees per hectare) | Swiss FluxNet |
| stem density, DBH ≥ 12 cm | 503 trees (2011) | Swiss FluxNet |
| leaf area index | 4.1 ± 0.3 m^2^ m^-2^ (June 2006) | Swiss FluxNet |
| maximum leaf area index | 1.7-5.5 m^2^ m^-2^ | @etzold_carbon_2011 |
| age of dominant *Fagus sylvatica* | 52-155 years | @etzold_carbon_2011 |
| age of dominant *Picea abies* | 105-185 years | @etzold_carbon_2011 |
| maximum age, *Fagus sylvatica* | approximately 150 years | Swiss FluxNet, LWF |
| maximum age, *Picea abies* | 120-170 years | Swiss FluxNet, LWF |

::: {.callout-note title="The stand numbers describe a 1.34 ha plot, not the footprint"}

Four rows of the table (top-height diameter, stem density and the two maximum
ages) are identical on the Swiss FluxNet site page and on the
[LWF plot page](https://lwf.wsl.ch/en/flaechen/laegeren/). They come from
measurements on the LWF plot. The plot has an area of **1.34 ha**. It was installed
on 1 May 2012 and spans 643-718 m elevation. The flux footprint is much larger and
spans two management regimes (see [Management and footprint](#management-and-footprint)).
The plot statistics describe the forest, but they are not an inventory of the area
that the fluxes come from.

:::

The LWF plot classifies the woodland association as *Galio odorati-Fagetum typicum*
to *Pulmonario-Fagetum typicum*, after Ellenberg and Klötzli (1972).

The eddy covariance system and the meteorological sensors of this dataset are
at 47 m, well above the mean canopy height of about 30 m
[@etzold_carbon_2011; @shekhar_contrasting_2024].

## Soil and geology

The bedrock is limestone, marl and sandstone, with transition zones between them
(Swiss FluxNet site page). In the World Reference Base classification, the soils
are **rendzic leptosols** (rendzinas) and **haplic cambisols**
[@etzold_carbon_2011]. The litter layer is thin: leaf litter decomposes nearly
completely within one year (Swiss FluxNet site page).

: Soil properties reported by @etzold_carbon_2011. {#tbl-site-soil}

| property | value |
|---|---|
| soil pH | 4.0-7.5 |
| soil carbon stock, 0-20 cm | 8.4-9.6 kg m^-2^ |

The pH range is wide because the two soil types differ. Rendzinas over limestone
are near-neutral to alkaline, and cambisols are acidic.

The [LWF plot page](https://lwf.wsl.ch/en/flaechen/laegeren/) classifies the same
soils in the WSL scheme as **calcareous brown soil, chromic luvisol and mixed
rendzina**. The World Reference Base pair above does not name the luvisol.

[Soil water content](Meteo_Data_SWC.md) and [Soil temperature](Meteo_Data_TS.md)
document the soil moisture and the soil temperature at the forest floor.

## Management and footprint

The forest is a high forest. The two halves of the flux footprint have different
management:

- The **southern** part is managed under Forest Stewardship Council certification.
  The certification started in 1998.
- The **northern** part is a nature reserve. Tree harvesting there stopped around
  the late 1990s.

Footprint modelling indicates that the eddy covariance fluxes come from both parts
in roughly equal proportion [@etzold_carbon_2011]. Thus the fluxes describe an
approximately even mixture of a managed and an unmanaged stand, not a single
management regime. The dataset holds no record of management events.

## Monitoring programmes and networks

In addition to Swiss FluxNet, the site belongs to several programmes. Thus more
than one measurement record exists at the same location:

- **Swiss FluxNet** (operated by the Grassland Sciences Group, ETH Zurich) runs the
  eddy covariance system that this dataset comes from [@shekhar_contrasting_2024].
- **NABEL** is the Swiss national network for air pollution monitoring, operated by
  EMPA. NABEL runs its own meteorological sensors on the same tower
  [@etzold_carbon_2011]. The meteorological products use the NABEL air temperature
  and radiation at 49 m as co-located references. WSL states that NABEL was present
  through 2017. In the data that this dataset uses, the NABEL series stops being
  independent in mid-2018. The meteorological products use this date, because it
  comes from the measurements and not from a report.
- **LWF**, the long-term forest ecosystem research programme of WSL (Swiss Federal
  Institute for Forest, Snow and Landscape Research), runs the 1.34 ha inventory
  plot described above.
- The **University of Zurich** (Soil Science and Biogeochemistry) and a second
  ETH Zurich group (Land-Climate Dynamics) also measure at the plot
  ([LWF](https://lwf.wsl.ch/en/flaechen/laegeren/)).
- **CarboEurope IP** is the European carbon flux network that the site joined at the
  start of the measurements (Swiss FluxNet site page).

The site is not an ICOS station. @shekhar_contrasting_2024 give ICOS Class 1
status for the subalpine site CH-Dav, not for CH-LAE. They study CH-Dav together
with CH-LAE.

## Further information

- [Swiss FluxNet site page for CH-LAE](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/):
  the site description, and the definitions of the numbered notes in the setup
  table of the [Yearly Notes](Yearly_Notes.md).
- [EC raw binary format for CH-LAE](https://www.swissfluxnet.ethz.ch/index.php/sites/site-info-ch-lae/ec-raw-binary-format-ch-lae/):
  the setup periods, their raw file ranges, and the notes that document
  corrections and unusable periods.
- [CH-LAE FP2022 (2004-2022)](https://doi.org/10.3929/ethz-b-000582198): an
  earlier published dataset of ecosystem fluxes and meteorological data from this
  site, in the ETH Research Collection [@hortnagl_ch-lae_2023].
- [WSL: Zindlen measurement tower](https://www.wsl.ch/de/ueber-die-wsl/versuchsanlagen-und-labors/flaechen-im-wald/messturm-laegeren-zindlen/):
  the tower, its history and the conditions of access.
- [WSL LWF: Lägeren plot](https://lwf.wsl.ch/en/flaechen/laegeren/): the
  long-term forest ecosystem research plot, its inventory statistics, and its
  deposition and foliar data.
- [Instrumentation](Instrumentation.md): the instruments at the site and their
  measurement periods.

## References

::: {#refs}
:::
