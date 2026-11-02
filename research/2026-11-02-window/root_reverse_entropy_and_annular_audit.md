# Audit: the exact reverse entropy boundary and its annular completion

Date: 2026-11-02. Author: /root. Status: NO_GAP_FOUND in the stated
fixed-age identities. Neither identity closes the unrestricted problem.

Complete frozen notes independently reconstructed:

- RBE `current_reverse_entropy_source_bregman.md`,
  `5007e48bfa7d942b4b23831442a2ebb1693fe592`.
- ARE `rank_annular_reverse_entropy_aggregation.md`,
  `ee113e857f0af54334aac6ff55233ce9079e3c51`.

ASP and RTP were reread in full. The separate root temporal-pairing
audit checks SRG's source germ and RCT's role. Independent direct and
current audits of the trace ingredients have also been read. The scalar
annular completion was derived independently by all three researchers
before the rank note was written.

## REA1. Reverse sign, jump conventions, and integrability

On a window of length at most 2h, reverse physical time by r=b-t.
The regulated posterior satisfies

`dY=(Y_-/h)dr+exp(r/h)dM-(1/h)dN_reverse`.

At a physical source the reverse prevalue is the physical right trace
g, and the reverse postvalue is the predictable physical left trace a.
The full jump is therefore a-g, not the bare count jump -1/h. Reverse
Ito has the nonnegative source remainder `D_Phi(a||g)`. After putting
the entropy faces back in physical order, ALL convex remainders have
a negative sign. This checks the sign in RBE5.

Fixed-h Doob estimates with Poisson count moments give all finite
moments of the regulated supremum on finitely many such windows.
This is sufficient for endpoint, finite variation, and source terms
of the bounded-curvature entropies in the note. The quadratic variation
bound ` [Y] <= 2 exp(4)[M]+2h^(-2)Delta N` pays the remainder.
Localization followed by dominated/monotone convergence retains
equalities, not just inequalities. No uniform h estimate is inferred.

With c=1/h, direct expansion gives

`c Phi'(g)-D_Phi(a||g)
       =Phi(a+c)-Phi(a)-D_Phi(a+c||g)`.

The source compensator may be applied to `Phi(a+c)-Phi(a)` because a
is the predictable incoming trace. Thus the source term can be written
using the true source intensity and the specified postphase germ,
without equating g with the actual postlabel mean a+c.

## REA2. Identification of the fine base current as a measure

The ordinary whole-graph posterior is the base conditional mean. At
fixed h, common spatial Gaussian observation recovers that mean in
the conditional-moment sense. Actual Poisson moments give uniform
integrability for both the entropy and reaction functions. Hence the
observed base current converges in distributions to

`C_h^Phi=d E Phi(a_h)
             +h^(-1) E[(a_h-lambda)Phi'(a_h)]dt`.

The reverse identity shows this distribution is a finite signed Radon
measure on every compact fixed-h strip. Its exact decomposition is

`C_h^Phi=E sum_source [D_Phi(a+c||a)-D_Phi(a+c||g)]delta_tau
                                              -E R_Phi,non`.

The continuous reverse quadratic-variation term and every non-source
reverse information jump remain in the nonnegative measure R_non.
The source contribution has a physical-time density: the Borel
postphase germ can be evaluated on the true mark compensator.
Only a negative singular-in-time part can remain. This does NOT
assert uniform total variation of the spatially observed prelimit
currents. Interval limits use the entropy faces or continuity endpoints.

For `psi(a)=(1+a)log(1+a)-a`, put A=1+a and G=1+g. The source scalar is

`(A+c)log(G/A)+A-G`.

Its derivative in G vanishes at G=A+c, which is the unique maximum.
The resulting envelope `(A+c)log(1+c/A)-c` is at most
`c log(1+c/A)`, hence at most `c log(1+c)`. The source rate is lambda,
so the upper measure bound has the critical coefficient
`lambda h^(-1)log(1+1/h)`. The normalization c=1/h is essential.

## REA3. The actual rejected jumps can be used, but do not close the bound

Apply SRG to every physical jump on one finite annulus. Its intensity
is bounded above and below there. The infinitesimal phase-germ trace
g is then one phase function on that entire postjump measure. Accepted
and rejected category coins inherit the same g; the coins do not
change the physical path. Predictable compensation identifies the
left trace a for every such jump as well.

Let k be the physical row on the annulus, j its constant even source
subrow, and p=j/k. A rejected jump contributes the genuine reverse
dissipation `D_Phi(a||g)` to R_non. Combining it with the accepted
source gives exactly

`j[D_Phi(a+c||a)-D_Phi(a+c||g)]-(k-j)D_Phi(a||g)
       =k[D_Phi(a+pc||a)-D_Phi(a+pc||g)]`.

This equality follows either by expansion or by the Bregman
barycenter identity. In particular the scalar optimizer is a+pc,
not a+c. All remaining dissipation keeps its favorable sign.

For psi the envelope is at most `jc log(1+pc)`. For a fixed positive
annular source fraction p, the leading logarithm persists. With an
h-dependent thinning j=theta_h, normalization to keep the source
mass equal to one gives `c_h=1/(h theta_h nu(annulus))` and
`p_h c_h=1/(h k nu(annulus))`: thinning cancels out of the problematic
argument. The warning in ARE7 is therefore correct.

The scalar maximizing choices are diagnostics of the inequality, not
constructed solutions of the launch PDE or realizations of the actual
receiving germ. Their existence proves that this algebra alone cannot
pay the remaining entropy gate.

## REA4. Precise current obligation

For the original ASP normalization one must prove a lower bound on
the sum of the actual source projection defects and all remaining
reverse dissipation that cancels the positive logarithmic term up to
O(1/h). Equivalently, enough information on the genuine receiving germ
must improve the exact current bound to the scale required by ASP8--9.

RCT identifies that germ on any PROVED source/continuous-clock phase
overlap, while CCP/TSP pay temporal traces there. These facts do not
establish the overlap or a quantitative source density against the
clock. A source is atomic in physical time; replacing it by a
continuous clock without paying the limiting jump cost is invalid.

This audit establishes a more precise finite-measure formulation of
the unresolved current. It does not turn an auxiliary contradiction
route into a proof of the exact Holder estimate.
