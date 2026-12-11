# Swiss relief, and how it carries into 3D

## What "Swiss relief" means

Swiss relief is the style of shaded relief on Swiss national maps: the
hand-painted mountains that make them look the way they do. It was worked
out in the first half of the twentieth century, above all by
[Eduard Imhof](https://en.wikipedia.org/wiki/Eduard_Imhof), and swisstopo
still draws its maps by these rules. A painter following them:

- lights the terrain from the upper left, always, whatever the real sun
  would do;
- bends that light a little from ridge to ridge, so that both flanks of
  every mountain keep their own tone and no ridge disappears;
- simplifies: small bumps are smoothed away, the main forms are drawn
  larger than life;
- uses aerial perspective: the high ground gets the strongest contrast, the
  valleys and lowlands turn paler and softer, as if seen through haze;
- colours the shadows cool and bluish and the lit slopes warm, and tints by
  elevation, from green lowlands to white summits.

The result is a picture of the land that reads at a glance, which plain
physical lighting of a height model never quite does. The
[Shaded Relief Archive](http://www.shadedreliefarchive.com/) and
[reliefshading.com](http://www.reliefshading.com/) show the originals.

## The idea here

Swiss relief maps are lit from the top left of the *sheet*. That was never a
compass direction; it is a direction relative to the reader. So in 3D the
light should be tied to the screen, not to the world:

- looking straight down, you get exactly the classic map;
- tilt and turn, and the light turns with you, so slopes never go flat or
  fall into silhouette;
- the rest of the painter's toolkit follows the view as well: the local
  adjustments that keep both flanks of a ridge apart, the amount of
  generalization (tied here to the size of a pixel on the ground), and the
  haze.

![World-fixed light against screen-fixed light](light.svg)

## More views

<table>
  <tr>
    <td><img src="lake_lucerne.png" alt="Lake Lucerne"></td>
    <td><img src="dark.png" alt="Piz Bernina, dark controls"></td>
  </tr>
</table>
