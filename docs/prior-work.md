# Prior work

None of the cartography here is new; the contribution is doing it per frame,
relative to a moving camera, over a whole country.

- Imhof, E. *Cartographic Relief Presentation*. De Gruyter, 1982 (German
  original 1965). The rules this project follows: illumination from the
  upper left, local adjustment of the light, generalization, aerial
  perspective, and the colours of shadow and light.
- Brassel, K. "A model for automatic hill-shading." *The American
  Cartographer* 1(1), 1974. The first automated Swiss-style shading, with
  the light turned locally per landform and contrast falling with elevation.
- Jenny, B. "An interactive approach to analytical relief shading."
  *Cartographica* 38(1–2), 2001. Local light direction and weight as
  something the cartographer edits region by region.
- Veronesi, F. and Hurni, L. "Changing the light azimuth in shaded relief
  representation by clustering aspect." *The Cartographic Journal* 51(4),
  2014. Deriving the local light rotation from the terrain itself, which is
  what the orientation field and the local light pass do here.
- Marston, B. E. and Jenny, B. "Improving the representation of major
  landforms in analytical relief shading." *IJGIS* 29(7), 2015, and
  Leonowicz, A. M., Jenny, B. and Hurni, L. "Automated reduction of visual
  complexity in small-scale relief shading." *Cartographica* 45(1), 2010.
  Shading a generalized terrain to keep the large forms: the pyramid and the
  per-pixel choice of scale come from here.
- Jenny, B. and Patterson, T. "Aerial perspective for shaded relief."
  *Cartography and Geographic Information Science* 48(1), 2021. The
  elevation-dependent contrast and haze.
- Jenny, B. et al. "Cartographic relief shading with neural networks." *IEEE
  TVCG* 27(2), 2021. A different route to the same look, trained on
  swisstopo's hand-painted relief.
- Losasso, F. and Hoppe, H. "Geometry clipmaps." *SIGGRAPH* 2004, and
  Strugar, F. "Continuous distance-dependent level of detail for rendering
  heightmaps." *Journal of Graphics, GPU, and Game Tools* 14(4), 2009. The
  nested wrapping windows of terrain and the morphing quadtree mesh.
- van Wijk, J. J. and Nuij, W. A. A. "Smooth and efficient zooming and
  panning." *IEEE InfoVis* 2003. The shape of the flights between places.
- Imhof, E. "Positioning names on maps." *The American Cartographer* 2(2),
  1975, and Been, K., Daiches, E. and Yap, C. "Dynamic map labeling." *IEEE
  TVCG* 12(5), 2006. Where names go, and what must not happen to them while
  the view moves: no popping, no flicker, no sliding.
- Ottosson, B. "A perceptual color space for image processing." 2020. The
  OKLab space the colour table is interpolated in.
