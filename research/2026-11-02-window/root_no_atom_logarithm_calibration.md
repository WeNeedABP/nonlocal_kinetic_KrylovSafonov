# A fixed nonatomic entrance-age kernel retaining the full leading logarithm

Date: 2026-11-02. Author: /root; independently checked by
/root/rank_source. Status: elementary proved
calibration of the precise remaining quantitative implication.
This is an abstract finite age kernel, not a construction of an
admissible source bridge or a counterexample to the launch target.

Take the single, age-parameter-independent probability measure

`kappa(dr)=1_(0<r<exp(-1)) dr/[r (log(1/r))^2]`.

For 0<u<exp(-1), its cumulative mass is
`kappa((0,u])=1/log(1/u)`. In particular kappa({0})=0 and its
total mass is one. Define the same exponential age transform as
in EAM,

`g_h=h^(-1) int exp(-r/h) kappa(dr)`.

For 0<h<exp(-2), integration over r<=h gives

`g_h >= exp(-1)/[h log(1/h)]`.

Splitting instead at r=sqrt(h) gives

`g_h <= 2/[h log(1/h)] + h^(-1) exp(-1/sqrt(h))`.

Consequently

`h g_h -> 0`, but
`log(1+g_h)/log(1/h) -> 1`.


The asymptotic can be sharpened without extra assumptions. Put
L=log(1/h). For sufficiently small h, integration up to h/L and
splitting at h L^2 give

`exp(-1/L)/(L+log L) <= h g_h
   <= 1/(L-2 log L)+exp(-L^2)`.

Hence `h log(1/h) g_h -> 1`, and therefore

`log(1+g_h)=log(1/h)-log log(1/h)+o(1)`.

The missing atom improves the source logarithm only by a
doubly logarithmic term in this single fixed example.

The first limit is also immediate from dominated convergence;
the two explicit inequalities prove the second without any
Tauberian theorem. Total kernel mass is deterministically one,
so all finite moments of that mass are bounded as well.

Thus removal of the zero-age atom, even together with every
finite kernel-mass moment, does not reduce the leading source
logarithmic coefficient. A closing argument must supply an
additional quantitative small-age condition, or pay the
logarithm by the actual reverse dissipation in JRS. This
calibration does not claim that the displayed kernel is realized
by the PCA limiting clock. Its sole purpose is to make the
missing quantitative inference explicit.
