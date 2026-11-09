# The natural-cutoff tensor and its positive shell boundary

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: NSB.
Status: **exact cutoff identities and a normalized-potential diagnostic**.
Independent audit requested.

This tests a specific new reason for reopening a changing-cutoff route:
the full unnormalized segment tensor is a positive measure increasing in
the cutoff radius. That fact is true. For the normalized quadratic
coefficient potential needed at kinetic scale, its shell contribution
has the unfavorable sign. A smooth radial multiplier gives nondecaying
log-radius oscillation of that normalized potential. This is a statement
about the indicated potential, not a counterexample to the target or to
an estimate that retains a different signed outer-jump functional.

## 1. The exact positive derivative of the full segment tensor

Fix a physical time, a finite positive phase measure mu, a measurable
increment-even row \(l\le q(z,w)\le L\), and \(0<\sigma<2\).
Write \(\nu(dw)=|w|^{-d-\sigma}dw\). In physical coordinates define

\[
M_R(dy)=\frac12\int\mu(dz)\int_{|w|\le R}
q(z,w)w\otimes w\,\nu(dw)
\int_{-1}^1(1-|\vartheta|)
\delta_{z+(0,\vartheta w)}(dy)d\vartheta.
\tag{NSB1}
\]

The row is always at the actual source z. For every R2>=R1,
\(M_{R2}-M_{R1}\) is a positive semidefinite matrix-valued measure.
For almost every R>0 its weak derivative is

\[
\begin{aligned}
\partial_RM_R(dy)=\frac12 R^{1-\sigma}
\int\mu(dz)\int_{S^{d-1}}q(z,R\omega)\omega\otimes\omega\,d\omega
\int_{-1}^1(1-|\vartheta|)
\delta_{z+(0,\vartheta R\omega)}(dy)d\vartheta.
\end{aligned}
\tag{NSB2}
\]

This follows by polar coordinates and the fundamental theorem for
Lebesgue integrals. It requires no radial derivative of q. Its total
trace lies between \(l|S^{d-1}|R^{1-\sigma}/2\) and
\(L|S^{d-1}|R^{1-\sigma}/2\).

The full generator has the exact distributional representation

\[
L_q^*\mu=\partial_{v_i}\partial_{v_j}M_{R,ij}
+J_{{\rm out},R},
\tag{NSB3}
\]

where \(J_{{\rm out},R}\) is the original full receiving action over
|w|>R. Differentiating gives

\[
\partial_RJ_{{\rm out},R}
=-\partial_{v_i}\partial_{v_j}(\partial_RM_{R,ij}).
\tag{NSB4}
\]

These identities keep all outer receivers. In Galilean coordinates the
two velocity derivatives are the corresponding D_s derivatives and the
segment displacement is \(L_s\vartheta w\); no other change is needed.

## 2. What positivity does, and the normalization that changes the sign

First fix any positive common convolution G for which P=mu*G is a
strictly positive density and all displayed integrals are finite. Let

\[
N_R=M_R*G,\qquad S_R=R\partial_RN_R\succeq0,
\qquad
V_R=\int\frac{\|N_R\|_F^2}{P^{2-p}},\quad 1<p<2.
\tag{NSB5}
\]

Then

\[
\partial_{\log R}V_R
=2\int\frac{\operatorname{tr}(N_RS_R)}{P^{2-p}}\ge0.
\tag{NSB6}
\]

The inequality uses positive semidefiniteness of both factors; they need
not commute. Thus the *raw* quadratic potential is increasing too.

Put \(a=2-\sigma>0\). At natural kinetic scale the elliptic coefficient
is normalized by R^a. The corresponding potential is

\[
W_R=R^{-2a}V_R,
\qquad
\partial_{\log R}W_R
=-2aW_R+
2R^{-2a}\int\frac{\operatorname{tr}(N_RS_R)}{P^{2-p}}.
\tag{NSB7}
\]

The last term is positive. The first term does not force the full
derivative to have either sign. This matters when R changes with the
observation age. If \(R(h)=\kappa h^{1/\sigma}\), and G=G_h also changes,
the chain rule separates

\[
\frac d{dh}W_{R(h)}(G_h)
=\partial_h^{\rm obs}W_{R(h)}(G_h)
+\frac1{\sigma h}\left[
-2aW_{R(h)}+
2R(h)^{-2a}\int
\frac{\operatorname{tr}(N_{R(h)}S_{R(h)})}{P_h^{2-p}}
\right].
\tag{NSB8}
\]

Here the observation derivative holds the tensor and R fixed; the second
term differentiates only the cutoff and its normalization. Thus replacing
\(-\partial_h^{\rm obs}W\) by a total negative derivative introduces
the bracket on the right with a **plus** sign.

The linear cancellation NSB4 does not cancel this nonlinear bracket by
itself. A proof that uses the actual outer action must show the relevant
nonlinear cancellation, not infer it from NSB4.

There is also a simple order test. At h2>h1, the raw tensor increases.
Hence replacing a fixed \(M_{R(h1)}\) in a smoothed quadratic potential
by \(M_{R(h2)}\) makes that potential larger. In a telescoping upper
bound for a smoothing drop, this has the opposite direction from the
needed lower comparison of the second term. Raw positivity alone does
not justify that comparison.

## 3. An explicit radial test of the normalized boundary

Take d=1 and choose m>delta>0 with
\(l\le m-\delta<m+\delta\le L\). On 0<r<r0 set

\[
q(r)=m+\delta\sin(\log r),\qquad q(-r)=q(r).
\tag{NSB9}
\]

Extend it measurably, or smoothly off zero, to all larger marks within
the same bounds. It is independent of the phase source. The elementary
integral is

\[
R^{-a}\int_0^Rq(r)r^{a-1}dr
=B(\log R)
:=\frac ma+\delta\frac{a\sin(\log R)-\cos(\log R)}{a^2+1}.
\tag{NSB10}
\]

B is strictly positive, nonconstant and 2pi-periodic in its argument.

For a completely legal finite-mass diagnostic take mu to be a centered
nondegenerate Gaussian phase probability, and G any fixed Gaussian
convolution, so P=mu*G is a nondegenerate Gaussian density. Since q is
source independent, the numerator in NSB5 is exactly

\[
N_R(z)=\int_0^R q(r)r^{a-1}
\int_{-1}^1(1-|\vartheta|)
P(z-(0,\vartheta r))d\vartheta\,dr.
\tag{NSB11}
\]

The symmetric segment average has expansion
\(P+r^2\partial_v^2P/12+O(r^4)\). Gaussian likelihood moments make
that expansion valid in the weighted quadratic integral defining V_R.
Consequently

\[
W_R=B(\log R)^2\int P^p+O(R^2),
\qquad
\partial_{\log R}W_R
=2B(\log R)B'(\log R)\int P^p+O(R^2).
\tag{NSB12}
\]

The constants are uniform for R in a fixed sufficiently small interval.
One can avoid a pointwise relative Taylor assertion: write V_R as the
double integral in r, r', vartheta, vartheta' of
\(\int P(z-(0,\vartheta r))P(z-(0,\vartheta'r'))P(z)^{p-2}dz\).
For a Gaussian P this is an analytic function of the two shifts near
zero. The symmetric segment averages remove its odd terms, and its
value at zero is \(\int P^p\). Differentiating the outer radial integral
proves the derivative estimate in NSB12 as well.

The positive variation of \(B^2\) over one period is strictly positive.
The O(R^2) derivative error is integrable in dlogR near zero. Therefore

\[
\int_0^{r0}\left(\partial_{\log R}W_R\right)_+
\frac{dR}{R}=+\infty.
\tag{NSB13}
\]

This occurs although every unnormalized \(M_R\) and V_R is increasing.
It uses no coefficient derivative in phase and no receiver asymmetry.

The same conclusion holds if G_R is a centered Gaussian whose covariance
tends smoothly to a fixed covariance at rate O(R^2), with logarithmic
derivative O(R^2). In particular one may let the additional natural-scale
velocity variance be proportional to R^2 while retaining a fixed
nondegenerate Gaussian birth prior. The observation contribution only
changes the integrable error in NSB12.

## 4. Smooth finite-core versions and exact scope

For each integer N one can replace q below a radius r_N by a constant,
using a smooth transition on [r_N,2r_N], and keep NSB9 above 2r_N.
Every such q_N is smooth as a function of the nonzero mark and constant
near zero, with the same fixed l,L. Choose r_N so that N full logarithmic
periods lie above the transition plus a fixed buffer. For R>=2r_N,
the error in the normalized scalar integral is bounded by
\(C(r_N/R)^a\), and its logarithmic derivative has the same bound.
The buffer can be fixed in terms of a,m,delta to make this smaller than
one quarter of the periodic positive variation per period. Hence the
positive variation of W_R over those N periods is at least

\[
c(a,m,\delta,p,P)N-C(a,m,\delta,p,P),
\qquad c>0.
\tag{NSB14}
\]

One explicit construction uses a smooth cutoff chi with chi=0 on
(-infinity,1] and chi=1 on [2,infinity), and
\(q_N(r)=m+\delta\,\chi(r/r_N)\sin(\log r)\) for r<r0. This stays in
the same bounds. The harmless large-radius continuation can be fixed
once for all N.

These are fixed-prior potential diagnostics. They do not assert a large
positive variation of the full physical entropy of an actual process;
the full outer action in NSB3 remains present. Nor do they identify q_N
with the folded Pucci selector of one native sharp-profile field.

## 5. What would reopen the route

NSB2 supplies a genuine positive shell measure, and NSB4 supplies its
exact cancellation with the linear outer generator. The normalized
quadratic coefficient potential alone does not turn that positivity
into a favorable telescope, even for phase-independent smooth rows.
A useful next mechanism must retain a signed nonlinear outer action,
choose a different potential with a proved shell sign, or fix the
coefficient label across the observation scales. It cannot simply
discard the positive term in NSB7 or assume its total variation is
structurally bounded.

The target and the spatial-only Krylov route both remain unresolved.

## 6. Provenance

- FST v2, `fixed_segment_tensor_native_coarse_refit.md`, blob
  `59d39643e1bcfea79a06556ecbedca48b80b5d34`: exact full segment tensor
  and full outer receiver representation.
- GFT, `gaussian_fixed_tensor_entropy_and_shear_geometry.md`, blob
  `b23ab2b0d716549e79b4621a2edfae7258285b9a`: quadratic matrix
  potential and Gaussian likelihood moments.
- GDT, `gaussian_density_telescope_unit_spatial_debit.md`, blob
  `019c5427fdd1a1abe9b7ee83811b85831abea6ee`: the fixed-cutoff
  density iteration whose natural-cutoff variant is being tested.
- NSB2, NSB7--8 and NSB10--14 are the new exact calculations here.
  This is narrower than the earlier KJN actual-forward changing-label
  obstruction and does not claim to replace its stronger law-specific
  construction.
