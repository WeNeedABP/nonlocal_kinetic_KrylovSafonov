# SPS35 — Stability of the actual source-weighted canonical pushforward

20 November 2026. Author: /root/duality_alternative.
**Auxiliary theorem; independent audit requested.**
The unrestricted target remains open.

Inputs: SWB35,
`alternative_source_weighted_normal_bands_and_canonical_fidelity.md`,
`4f05d7bc2818091e9c0446ebdc1ee51c7161f8b4`;
NMC35 `a184897d6fc9dd7f61f0823978ad869e63374a71`;
PMC35 `62ec4115bbf6a9e50a6257fb60ce583418dcdf01`.
GCC35 v2,
`original_gauge_invariant_colour_current_and_interface_flux.md`,
was read in full to separate this comparison from its already established
gauge cancellation and signed branch-transfer formulas.

SWB's source-weighted gradient estimate has a physical consequence:
a uniform perturbation of an admissible convex dual changes its ACTUAL
source-weighted contact occupation by at most the square root of that
perturbation against fixed smooth physical tests. The source is allowed
to change with the dual. It is not silently held fixed, replaced by an
observed old source, or assumed bounded pointwise.

## 1. Precise local statement

Use
\[
 {\cal D}=\partial_t-(B^Tp)\cdot\nabla_p,\qquad \operatorname{tr}B=0.
\]
Let \(u,v\) be convex in \(p\), locally Lipschitz at each finite stage,
and suppose on one enlarged interior patch
\[
 |u|+|v|\le M_0,\quad
 |\nabla_pu|+|\nabla_pv|\le M_1,\quad
 {\cal D}u,\ {\cal D}v\le C,\quad
 \|v-u\|_\infty\le\varepsilon,\quad 0<\varepsilon<1 .
 \tag{P1}
\]
The SAME fixed \(C\) defines their actual positive reserves
\[
 R_u=C-{\cal D}u,\qquad R_v=C-{\cal D}v.
 \tag{P2}
\]
The one-sided source and bounded-potential argument gives uniform local
\(L^1\) bounds for both reserves. No uniform two-sided time derivative
bound is required.

Fix a smooth compact normal/time weight \(a(t,p)\), supported strictly
inside the declared patch. It may have either sign. Let
\(\varphi(t,z)\) be \(C^1\) in time and \(C^2\) in the physical variable
\(z\), with bounded displayed derivatives on the bounded range of all
normal gradients. Then
\[
 \boxed{\displaystyle
 \left|\int a R_v\varphi(t,\nabla_pv)
             -\int a R_u\varphi(t,\nabla_pu)\right|
       \le C_{a,\varphi}\sqrt{\varepsilon}.}
 \tag{P3}
\]
The constant depends on the nested patch, (P1), the norm of \(B\), the
weight and physical test, but not on stage-dependent second derivatives
or two-sided time Lipschitz constants. All integrals include \(dt\,dp\).

Thus (P3) compares the actual pushforward measures
\[
 (t,\nabla_pu)_\#(aR_u\,dt\,dp),\qquad
 (t,\nabla_pv)_\#(aR_v\,dt\,dp).
 \tag{P4}
\]
When \(a\ge0\), both are positive finite measures. This is stronger than
merely comparing the two maps against a fixed old source measure.

## 2. A path of admissible potentials

First assume \(u,v\) are smooth. Put
\[
 d=v-u,\qquad u_s=u+sd,\qquad
 Z_s=\nabla_pu_s,\quad H_s=D_p^2u_s,\quad
 R_s=C-{\cal D}u_s=(1-s)R_u+sR_v
 \tag{P5}
\]
for \(0\le s\le1\). Every \(u_s\) is admissible with the same uniform
bounds. In particular NMC's real time/normal cutoff calculation gives
\[
 \sup_{0\le s\le1}\int_{\operatorname{supp}a}
                          R_s\operatorname{tr}H_s\le C.
 \tag{P6}
\]
A fixed larger positive cutoff is used for this estimate; its genuine
time and normal boundary terms are bounded exactly as in SWB (SW5).
No boundary product is omitted.

SWB's convex-gradient stability, applied once to \(u,v\), gives
\[
 \int_{\operatorname{supp}a}
             (R_u+R_v)|\nabla_pd|^2\le C\varepsilon .
 \tag{P7}
\]
Therefore the same estimate holds with any \(R_s\) in place of
\(R_u+R_v\).

Define
\[
 I(s)=\int aR_s\varphi(t,Z_s).
\]
Since \(\partial_sR_s=-{\cal D}d\) and
\(\partial_sZ_s=\nabla_pd\),
\[
 I'(s)=\int -a({\cal D}d)\varphi(t,Z_s)
          +aR_s\nabla_z\varphi(t,Z_s)\cdot\nabla_pd.
 \tag{P8}
\]
The vector field \({\cal D}\) has zero divergence. Moreover
\[
 {\cal D}Z_s=BZ_s-\nabla_pR_s,\qquad
 {\cal D}\big[\varphi(t,Z_s)\big]
   =Y_z\varphi(t,Z_s)-\nabla_z\varphi(t,Z_s)\cdot\nabla_pR_s,
 \tag{P9}
\]
where \(Y_z=\partial_t+(Bz)\cdot\nabla_z\).

Integrate the first term of (P8) in time/normals, then integrate the
\(\nabla_pR_s\) term in normals. The exact result is
\[
 \begin{split}
 I'(s)={}&
  \int d({\cal D}a)\varphi(t,Z_s)
  +\int ad\,Y_z\varphi(t,Z_s)\\
 &+\int R_s d\,\nabla_pa\cdot\nabla_z\varphi(t,Z_s)\\
 &+\int a d R_s H_s:D_z^2\varphi(t,Z_s)\\
 &+2\int aR_s\nabla_pd\cdot\nabla_z\varphi(t,Z_s).
 \end{split}
 \tag{P10}
\]
The factor TWO in the last term is essential: one copy comes from
differentiating the contact map, and one from the source integration
by parts. No cancellation between those copies is claimed.

The first two lines of (P10) are bounded by \(C\varepsilon\), using
the actual cutoff derivatives and the local source \(L^1\) bound.
The Hessian line is bounded by \(C\varepsilon\) by (P6).
Cauchy--Schwarz and (P7) bound the final line by
\[
 C\left(\int_{\operatorname{supp}a}R_s\right)^{1/2}
   \left(\int_{\operatorname{supp}a}R_s|\nabla_pd|^2\right)^{1/2}
 \le C\sqrt\varepsilon .
 \tag{P11}
\]
Integrating in \(s\) proves (P3).

This proof keeps the precise test costs. In particular a changing
physical test whose time or phase derivatives diverge cannot be
inserted while retaining the same constant.

## 3. Nonsmooth potentials and the order of approximation

For fixed locally Lipschitz \(u,v\), use the common transported
coordinates \(\pi=e^{tB^T}p\) and the SAME positive compact
space-time convolution. Transform back. The upper bounds for
\({\cal D}\), normal convexity and the sup-norm difference in (P1)
are preserved on smaller patches. All estimates in Section 2 are
uniform under this smoothing.

The regularized gradients converge almost everywhere. Each regularized
reserve converges strongly in local \(L^1\) to its own actual reserve:
in transported coordinates it is the convolution of the fixed \(L^1\)
function \(R_u\), respectively \(R_v\). The bounded continuous factor
\(\varphi(t,Z_s)\), together with almost-everywhere gradient convergence,
therefore permits the left side of (P3) to pass to the stated
pushforward integrals. Strong \(L^1\) of the reserve, rather than a
formal multiplication of weak limits, is the needed step here.

The right-side estimates use only the uniform constants in (P1).
Consequently the resulting bound is uniform over a family of finite
stages. This does not assert strong convergence of the reserves when
the ORIGINAL native stage itself changes; the theorem compares the
two declared potentials at each stage and has a uniform quantitative
error between them.

## 4. Application to PMC's changed canonical source carrier

Take \(u=\Phi\), the original full-normal dual, and \(v=\Phi_e\), the
dual of PMC's primal mollification. Use the same fixed upper constant
\(C\), large enough for both declared inequalities. PMC gives
\(\|\Phi_e-\Phi\|_\infty\le Ce\), with uniform local slope bounds.
The actual reserves are
\[
 R=C-{\cal D}\Phi,\qquad
 R_e=C-{\cal D}\Phi_e.
 \tag{P12}
\]
Thus for every fixed smooth compact physical test,
\[
 \left|\int aR_e\varphi(t,Z_e)
            -\int aR\varphi(t,Z)\right|
                    \le C_{a,\varphi}\sqrt e ,
 \quad Z_e=\nabla_p\Phi_e,\quad Z=\nabla_p\Phi.
 \tag{P13}
\]

At the new smooth canonical points,
\[
 R_e(t,p)=(C+Y\Gamma_e)(t,Z_e),\qquad
 dp=m_e(t,z)\,dz,\quad m_e=\det D_z^2\Gamma_e.
 \tag{P14}
\]
Hence the first measure in (P13) is precisely the OWN source-weighted
canonical measure \((C+Y\Gamma_e)m_e\,dt\,dz\), with the declared normal
weight pulled back. It is not a Gaussian convolution of the old
canonical measure.

If a compact physical test has all its normal preimages, under BOTH
maps, inside one normal plateau of \(a\), properness permits \(a\) to
be chosen equal to the desired time cutoff there. Then (P13) is a
local physical source-measure comparison without an extra normal
cutoff factor on the test's support. The proof still retains and pays
all normal cutoff terms outside that support.

## 5. Labelled source occupations

The joint duals \(\Phi,\Phi_e\) are convex in \((p,\eta)\). Their
parameter slopes belong to \([-\delta,0]\). Apply (P3) in the augmented
normal space, with zero transport drift in the extra coordinate.
The corresponding physical gradient is
\[
 (\nabla_p\Phi,\partial_\eta\Phi)=(Z,-\delta I),\qquad
 (\nabla_p\Phi_e,\partial_\eta\Phi_e)=(Z_e,-\delta b_e).
 \tag{P15}
\]
Here \(I\) is the exact native binary contact label almost everywhere
on the original full normal/parameter carrier. A fixed linear
rescaling of the extra physical coordinate gives, for every fixed
smooth \(\varphi(t,z,b)\),
\[
 \boxed{\displaystyle
 \left|\int a(t,p,\eta)R_e\varphi(t,Z_e,b_e)
       -\int a(t,p,\eta)R\varphi(t,Z,I)\right|
       \le C_{a,\varphi,\delta}\sqrt e .}
 \tag{P16}
\]
This version includes the real parameter cutoff as part of \(a\).
Its derivatives enter the bound in (P10); it is not an argument for
discarding a parameter boundary current.

The unlabelled comparison (P13) is valid at each fixed parameter with
uniform constants. The labelled comparison (P16) is an augmented,
parameter-integrated assertion. The separate SWB estimate supplies
the stronger fixed-parameter impurity bound
\[
 \int R_e b_e(1-b_e)\,dt\,dp
                  \le Ce(1+|\log e|).
 \tag{P17}
\]
Neither statement is substituted for the other.

There is also a direct same-normal displacement estimate:
\[
 \int R_e|Z_e-Z|^2\le Ce .
 \tag{P18}
\]
Thus source-weighted mass of the new carrier cannot be placed far
from its paired old genuine contacts without the displayed cost.
This remains useful even for a time-dependent measurable description
of the old contact sets; it requires no derivative of that description.

## 6. Exactly what is still not transferred

The theorem compares \(R\,dp\) and \(R_e\,dp\) pushed to physical
contact coordinates. It does NOT identify or compare the full
Hessian-weighted matrices
\[
 (\nabla_p\Phi)_\#(R D_p^2\Phi\,dp),\qquad
 (\nabla_p\Phi_e)_\#(R_eD_p^2\Phi_e\,dp).
\]
Those matrices may contain order-one singular face currents. SWB
bounds the source mass of a normal band by its width, but an inverse
width Hessian can still leave an order-one matrix trace.

Nor does (P13) permit a merely measurable original kernel
\(k(t,z,w)\) to be evaluated at the changed source point without a
new argument. Its weak comparison is against fixed smooth tests;
a uniform continuity modulus for the rough row has not been supplied.
Subresources such as an original birth or receiving cost bounded by
\(R\) are not automatically transported as their own named densities.

Finally GCC35's null cofactor gauge and its signed branch transfer
remain exactly as derived there. The positive physical floor
\(M_e\ge A_e m_e\) is attached to \(M_e=R_e\operatorname{cof}D^2\Gamma_e\).
Subtracting its constant cofactor gauge changes the positive matrix
to a potentially signed one. The comparison (P13) pays the changed
source occupation but does not by itself pay that off-contact
cofactor change or the real parameter flux.

**Executable continuation:** combine (P16) with the exact GCC/PMC
gauge-invariant current, retaining its Hessian/face term. Determine
whether the remaining signed transfer admits a genuine original
source representation or a native estimate beyond an undifferentiated
source-occupation bound. No such closing representation is claimed
in this note.
