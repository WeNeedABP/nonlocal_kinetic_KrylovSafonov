# Independent audit of the full-quadrant identity and modulation obstruction

Date: 2026-10-25. Auditor: `/root/phase_selection/audit_pas/audit_cantor`.
Verdict: **NO GAP FOUND in the stated smooth, scalar-rate, bounded-jump,
instantaneous scope.** The full original-posterior negative-part estimate
and its proposed moment-plus-shape form bound are false in that scope.
The collision calculation gives an unbounded positive instantaneous
derivative at one sufficiently large fixed ellipticity contrast. It does
not establish a time-integrated obstruction or refute the target estimate.

## 1. Frozen sources, provenance, and exact scope

The author confirmed that these versions were frozen before the audit.
I read the complete files and independently checked their local hashes:

| Source | SHA256 | Git blob |
|---|---|---|
| `full_quadrant_bounded_jump_identity_20261025c.md` (FQB) | `28c35e17b4fc26a7a8202bd195427cde969b734a1394624ccb0c06e41645681b` | `9552b824b4a5c422805a48ca14a639daa302af6c` |
| `full_quadrant_modulation_obstruction_20261025c.md` (FQM) | `d9ea8ece086f39ba223d3e5b74c543d58e1a284b3b87aa2c2ca004bff0d0766a` | `c06e123821e13fa1051da9ded0e75957f1f62033` |

Supporting files read, with their exact inspected versions:

| Dependency | SHA256 |
|---|---|
| `quadrant_entropy_collision_reduction_20261025c.md` (QEC) | `133f5644e3ad6de5c75a2063d7f26ed4ef92a29c350a951e05b27d660c110388` |
| `quadrant_zero_mode_correction_20261025c.md` (QZM) | `b2f35a1a9daf8ee1ae08e13b8cced8909bef0a25b94637cee0da8bc32e1bf41f` |
| `two_copy_critical_hilbert_budget_20261025c.md` (TCH) | `6fa9a1c4e67cef552bc818a4d84dadd797b8f99f3f0f2906490591f9f4d6e594` |
| `critical_odd_power_endpoint_20261025c.md` (COE) | `9e579901d6fcc541d33018446e7aaa80712c1f226b79a264ce39e9a11657d4f1` |
| `markov_krein_quadrant_negative_budget_20261025c.md` (MKQ) | `7e7d98493afa20b73d4756b23db36a596ca1875cbde8c7b6d439c32e93a45e97` |

TCH and COE were previously independently reviewed in
`two_copy_critical_hilbert_audit_20261025c.md`; their source hashes above
remain unchanged. This audit reconstructs the new identity and example;
it does not infer validity from that earlier review or from author status.
`launch_message.txt`, SHA256
`9d8c9065fd490794938cab0a395c347880bcb36568668eedf97b4b873eb09275`,
was used only to identify the research target and distinguish it from
these auxiliary claims. Numerical probes were not used as proof. No
source, checkpoint, or summary file was edited.

The audited claims require one velocity dimension, \(0<\sigma<1\), smooth
probability posterior fields on a finite periodic mass-label circle,
finite second moment, and scalar source rates multiplying the fixed
increment-even bounded-jump generator. FQM uses smooth compact-velocity
fields and smooth rates for each member of the sequence. At the
transport instant, mass is spatially constant and conditional mean is
exactly zero. There is no uniform bound on spatial/velocity derivatives
of the sequence or its rates, and none is required by these claims.

## 2. Physical normalization and the zero mode

Write the label circumference as \(M\), take normalized spatial
coefficients

\[
 \Pi_n(\xi)=\frac1M\int_0^M e^{-2\pi ina/M}
                \int_{\mathbb R}e^{-i\xi v}\pi_a(v)\,dv\,da,
\]

and use inverse velocity Fourier normalization \(1/(2\pi)\).
The spatial Hilbert transform has multiplier \(-i\operatorname{sgn}n\).
With

\[
 C_e=2\Gamma(1+\sigma)\sin(\pi\sigma/2),\qquad
 C_o=2\Gamma(1+\sigma)\cos(\pi\sigma/2),
\]

the nonzero-frequency transforms of the even and odd powers are

\[
 \widehat{|\cdot|^\sigma}=-C_e|\xi|^{-1-\sigma},\qquad
 \widehat{h}=-iC_o\operatorname{sgn}\xi|\xi|^{-1-\sigma},
 \quad h(v)=\operatorname{sgn}(v)|v|^\sigma.
\]

Both \(C_e,C_o\) are positive. Thus the operator

\[
 T\pi=-\frac{|\cdot|^\sigma*\pi}{C_e}
              +\frac{H_a(h*\pi)}{C_o}
\]

has symbol \((1-\operatorname{sgn}n\operatorname{sgn}\xi)
|\xi|^{-1-\sigma}\) on \(n\ne0\). The two skew-adjoint operators in its
second term commute, so their composition is symmetric; the first term
is symmetric directly. Consequently \(E_{\rm full}=\langle\pi,T\pi\rangle\)
has variation \(2\langle\pi',T\pi\rangle\).

The spatial zero mode is the physical negative pair-power term of the
global posterior. It is finite and is part of \(E_{\rm full}\). It cannot
be replaced by the divergent expression
\(\int |\widehat{\bar\pi}(\xi)|^2|\xi|^{-1-\sigma}d\xi\).
Removing it would change the collision potential from the full local
logarithm to the relative logarithm. QZM's correction is therefore
substantive, and FQB retains exactly the required term.

The even endpoint is bounded by \(C_\sigma(M+\sqrt{MM_2})\) using
\(|v-w|^\sigma\le C_\sigma(1+|v|+|w|)\). The odd endpoint has that same
bound by the Gaussian representation in TCH1: high feature scales give
an integrable \(Mt^{-1-\sigma/2}\) bound, and low scales give
\(\sqrt{MM_2}t^{-(1+\sigma)/2}\). Hence the whole physical functional has
uniformly bounded endpoints on the FQM sequence.

At constant mass \(m\) and zero mean, physical transport is
\(\pi_\tau=-mv\partial_a\pi\), so

\[
 \partial_\tau\Pi_n=m\frac{2\pi n}{M}\partial_\xi\Pi_n.
\]

The physical quadratic energy has a prefactor \(M/(2\pi)\) in its
nonzero-mode Fourier formula. These two factors cancel on differentiating.
Integration by parts therefore gives, with integer spatial indices,

\[
 (E_{\rm full})'_{\rm tr}
 =-m(1+\sigma)\sum_{n\ne0}|n|
    \int(1-\operatorname{sgn}n\operatorname{sgn}\xi)
          |\Pi_n(\xi)|^2|\xi|^{-2-\sigma}d\xi.
\]

This fixes the physical constants even if QEC's phrase about omitted
Fourier constants is read ambiguously. For \(M=2\pi\), all these spatial
normalizations agree directly. At zero velocity frequency,
\(\Pi_n(0)=0\) and a first moment give \(\Pi_n(\xi)=O(\xi)\), so the
boundary term is \(O(|\xi|^{1-\sigma})\to0\) and the derivative is locally
integrable for \(\sigma<1\). Smooth compact support handles infinity and
spatial summation. The zero spatial mode has zero transport tangent
because the integral of a periodic spatial derivative vanishes. None of
these facts permits its deletion in the collision calculation.

## 3. The bounded-jump collision identity

Distinguish the kernel intensity \(\kappa_L>0\) from FQM's later
velocity-scaling exponent. Let

\[
 L_1\phi(v)=\kappa_L\int_{|w|\le1}
          [\phi(v+w)-\phi(v)]|w|^{-1-\sigma}dw.
\]

The full stable generator has multiplier \(-c_\sigma|\xi|^\sigma\), where

\[
 c_\sigma=\frac{2\pi\kappa_L}{C_e}.
\]

Indeed the full cosine integral is \(2\pi/C_e\). If the backward
generator is \(a(a,v)L_1\) with \(\lambda\le a\le\Lambda\), its forward
tangent is \(L_1(a\pi)\). Self-adjointness yields the exact variation
\(2\int a\pi L_1(T\pi)\). There is no source-rate commutation: the
rate stays inside the forward source \(a\pi\).

### 3.1. Even critical logarithm

For \(x\ne0\), write

\[
 I_\sigma(x)=\int_0^1
 \frac{|x+w|^\sigma+|x-w|^\sigma-2|x|^\sigma}{w^{1+\sigma}}dw.
\]

For \(0<|x|<1/2\), substituting \(w=|x|u\) gives a near-zero integrand
\(O(u^{1-\sigma})\); for \(u\ge2\) it is \(2/u\) plus an integrable
remainder. Thus \(I_\sigma(x)=2\log(1/|x|)+O_\sigma(1)\), uniformly
as \(x\to0\). On compact sets away from zero the integral is bounded,
including the integrable cusp at \(w=|x|\). At large \(x\), a centered
Taylor estimate gives \(O_\sigma(|x|^{\sigma-2})\). Consequently

\[
 \frac{I_\sigma(x)}{2\pi}=-\frac{\log|x|}{\pi}+r_e(x),\qquad
 |r_e(x)|\le C_\sigma(1+\log_+|x|).
\]

The factor \(2\pi\) is essential here. Setting
\(L_a(v)=-\int\log|v-w|\pi_a(w)dw\), the even part is

\[
 L_1[-|\cdot|^\sigma*\pi_a/C_e]
        =-c_\sigma L_a/\pi-c_\sigma(r_e*\pi_a).
\]

Its source-weighted remainder is bounded by
\(C_{\sigma,\kappa_L}\Lambda(M+M_2)\), using
\(\log_+|v-w|\le C(1+v^2+w^2)\). The cusp generator itself is infinite
at \(x=0\); that is a null set in this kernel calculation. Its logarithmic
singularity is locally integrable after convolution with smooth
densities. Absolute centered-difference estimates near that set justify
the convolution/Fubini step. A full-tail even-power generator would have
a critical logarithmic divergence at infinity; this audit does not use
such a generator on the even cusp.

### 3.2. Odd sign kernel and the large-jump remainder

The full centered stable integral of \(h\) converges. At infinity the
terms \(h(x+w)+h(x-w)\) have size \(O_x(|w|^{\sigma-1})\), while the
constant term has integrable tail. Fourier transformation, interpreted
through the convergent centered integral or a cutoff limit, gives

\[
 L_\infty h=-\frac{c_\sigma C_o}{2}\operatorname{sgn}x.
\]

The sign and factor \(1/2\) follow from
\(\widehat{\operatorname{sgn}}=-2i\,\mathrm{PV}(1/\xi)\).
Oddness excludes an additive constant. This is a signed critical
cancellation, not an absolute estimate of the two separate odd tails.

Set \(B=L_1-L_\infty\). Its multiplier is nonnegative and satisfies

\[
 b(\xi)=\kappa_L\int_{|w|>1}(1-\cos\xi w)|w|^{-1-\sigma}dw
       \le C_\sigma\kappa_L\min(|\xi|^\sigma,1).
\]

Since \((\operatorname{sgn}*\pi_a)(v)=2F_a(v)-1\) and \(H_a1=0\),

\[
 H_a[(L_1h)*\pi]/C_o=-c_\sigma H_aF_a
                         +H_a[(Bh)*\pi]/C_o.
\]

To check the last term without a false pointwise Hilbert estimate, put
\(A(a,\xi)=\widehat{a\pi}_v\) and \(\Pi(a,\xi)=\widehat\pi_v\).
Their bounds are

\[
 \|A\|_{L^2_a}\le\Lambda\sqrt M,\qquad
 \|\Pi_\perp\|_{L^2_a}
       \le\min(\sqrt M,|\xi|\sqrt{M_2}).
\]

For the second inequality, the spatial projection is a contraction,
and subtracting the constant \(1\) before projection gives
\(|\Pi(a,\xi)-1|\le|\xi|\mathbb E_{\pi_a}|V|\). The multiplier modulus
of \((Bh)/C_o\) is \(b(\xi)|\xi|^{-1-\sigma}\). Parseval and
Cauchy--Schwarz therefore yield

\[
 \left|\int a\pi\,H_a[(Bh)*\pi]/C_o\right|
       \le C_\sigma\kappa_L\Lambda(M+\sqrt{MM_2}).
\]

Near zero, the multiplier is at most \(C/|\xi|\), and
\(\Pi_\perp\) supplies the missing \(\xi\). Above unit frequency,
\(|\xi|^{-1-\sigma}\) is integrable. The rate can depend arbitrarily
on label and velocity; no derivative or continuity bound on it enters
this estimate.

Combining both components proves exactly

\[
 (E_{\rm full})'_{\rm coll}
       =-2c_\sigma\int a\pi U_{\rm full}+R,\qquad
 U_{\rm full}=L_a/\pi+H_aF_a,
 \quad |R|\le C_{\sigma,\kappa_L}\Lambda(M+M_2).
\]

For smooth bounded rates this is an ordinary generator-tangent identity.
The displayed integrability estimates also define and justify its weak
pairing extension to bounded measurable rates by approximation. This is
not a separate assertion of differentiability of an unspecified rough
actual-law evolution. FQM uses only the smooth-rate case.

## 4. Real-velocity branch construction and uniform logarithmic asymptotics

Fix \(M=2\pi\). Choose a smooth positive duty cycle \(f\) with a low
plateau \(f_{\min}\) on an interval \(J\), maximum below one, and
\(D=\bar f-f_{\min}>1/(1+\sigma)\). Such a choice is possible for every
fixed \(0<\sigma<1\): make \(f_{\min}\) small, its plateau short, and
the value on most of the circle close to one. All these choices are
fixed before \(N\to\infty\).

A periodic smooth \(B\) can satisfy the stated small amplitude and be
\(-\beta a\) on a neighborhood of \(\overline I\). The interval and
\(\beta>0\) can be chosen small enough to meet the amplitude bound.
With

\[
 p_0=f(Na),\quad p_+=(1-f(Na)-B)/2,\quad
 p_-=(1-f(Na)+B)/2,
\]

all weights have fixed positive lower bounds. For an even smooth
probability bump \(g\) supported in \((-1/10,1/10)\), the three branches
centered at \(B(a)+c_j\), \(c_j=-1,0,1\), have mass one and mean

\[
 B+p_+-p_-=0
\]

exactly. Their velocity supports and all positive moments are uniformly
bounded before rescaling. This uses real velocities, without a periodic
velocity approximation.

On branch \(j\), at \(v=B(a)+c_j+z/N\), the local log self-term is

\[
 p_j(a)\left[\log N-\int g(y)\log|z-y|dy\right].
\]

The second term is bounded uniformly on the compact \(z\)-support;
the other branch terms are bounded because their separations are at
least \(1-O(1/N)\). Therefore \(L_a(v)=p_j(a)\log N+O(1)\), uniformly
even when \(a\notin I\).

For the Hilbert term, keep this \(v\) fixed while integrating over the
source label \(c=a+y\). A fixed \(d>0\) works for every \(a\in I\), with
\(\beta d<1/4\), and the branch's local CDF is

\[
 p_j(a+y)G(N\beta y+z).
\]

The Hilbert kernel is \(-1/(\pi y)+O(y)\). For a fixed sufficiently
large \(C\), the CDF factor equals one on \(y\ge C/N\) and zero on
\(y\le-C/N\). On \(|y|\le C/N\), substitute \(u=Ny\), subtract the
value at \(u=0\) in the principal value, and use the uniform Lipschitz
bound of \(p_j(a+u/N)G(\beta u+z)\) on this fixed interval. The
contribution is uniformly \(O(1)\), including all phases \(Na\) and
all \(z\) in the bump support.

On \([C/N,d]\), the slow mean weight gives
\(-\bar p_j(a)\log N/\pi+O(1)\), since
\(\bar p_j(a+y)-\bar p_j(a)=O(y)\). The oscillatory part is a fixed
multiple of

\[
 \int_C^{Nd}\frac{f(Na+u)-\bar f}{u}\,du.
\]

A bounded periodic primitive and integration by parts bound this
uniformly in phase and upper endpoint. Other branches' local CDFs are
identically zero or one; their symmetric principal-value integrals are
bounded by the same primitive argument, with smooth cancellation near
zero. Outside this fixed label neighborhood the Hilbert kernel is
integrable and every CDF lies in \([0,1]\). This proves the claimed
uniform asymptotics

\[
 H_aF_a(B(a)+c_j+z/N)
        =-\bar p_j(a)\log N/\pi+O(1),
\]

and hence

\[
 U_N(a,B(a)+c_j+z/N)
       =[p_j(a)-\bar p_j(a)]\log N/\pi+O(1).
\]

In particular the central low plateau has coefficient \(-D/\pi\).
The constants may depend on the fixed profiles, \(I\), and \(\beta\);
they do not depend on \(N,a,z\). No localization error grows with \(N\).

## 5. The full \(O(N)\) shape estimate and velocity scaling

The characteristic function is exactly

\[
 \Pi_N(a,\xi)=\widehat g(\xi/N)e^{-i\xi B(a)}
 [f(Na)+(1-f(Na))\cos\xi+iB(a)\sin\xi].
\]

The sign of the imaginary term follows from \(p_--p_+=B\), and agrees
with the chosen velocity Fourier convention. At \(|\xi|\le1\), exact
mass and mean cancellation give \(\|\Pi_N-1\|_2\le C|\xi|^2\).
Differentiation gives \(\|\partial_a\Pi_N\|_2\le CN|\xi|^2\): the
fast derivative multiplies \(1-\cos\xi\), and the linear terms from
differentiating \(B\) cancel. For \(|\xi|\ge1\), the elementary bounds
are \(\|\Pi_N\|_2\le\sqrt M\) and
\(\|\partial_a\Pi_N\|_2\le C(N+|\xi|)\).

Spatial Fourier Cauchy--Schwarz gives

\[
 \sum_n|n||\Pi_{N,n}(\xi)|^2
 \le C\|\Pi_N-\mathrm{constant}\|_2\|\partial_a\Pi_N\|_2
 \le\begin{cases}CN|\xi|^4,&|\xi|\le1,\\
                   C(N+|\xi|),&|\xi|\ge1.
    \end{cases}
\]

Using the constant \(1\) in the first range and zero in the second is
valid because the zero spatial mode does not contribute to the sum.
Therefore even the sum **without** a quadrant multiplier obeys

\[
 \sum_{n\ne0}|n|\int|\Pi_{N,n}(\xi)|^2|\xi|^{-2-\sigma}d\xi
 \le CN\int_0^1\xi^{2-\sigma}d\xi
     +C\int_1^\infty(N+\xi)\xi^{-2-\sigma}d\xi
 \le C_\sigma N.
\]

The upper-frequency integral needs \(\sigma>0\). All frequencies are
included; no unestimated tail is hidden by the shrinking velocity bumps.
The bracket in FQM's \(D_\sigma\) lies in \([0,2]\), so the same bound
holds for \(D_\sigma\).

Choose \(1/(1+\sigma)<\kappa<D\), set \(r_N=N^{-\kappa}\), and rescale
\(\widetilde\pi_a(v)=r_N^{-1}\pi_a(v/r_N)\). Direct substitution gives

\[
 \widetilde L_a(r_Nv)=L_a(v)-\log r_N,\qquad
 \widetilde F_a(r_Nv)=F_a(v),\qquad
 \widetilde U_N(a,r_Nv)=U_N(a,v)+\kappa\log N/\pi.
\]

The Fourier substitution \(\eta=r_N\xi\) gives exactly

\[
 D_\sigma(\widetilde\pi^N)=r_N^{1+\sigma}D_\sigma(\pi^N)
                  \le CN^{1-\kappa(1+\sigma)}\longrightarrow0.
\]

The mean remains zero and \(M_2=O(r_N^2)\). On the central low plateau,
\(\widetilde U_N=(\kappa-D)\log N/\pi+O(1)\). The label measure of
\(a\in I\) with \(Na\bmod2\pi\in J\) is
\(|I||J|/(2\pi)+O(1/N)\). Integrating the whole central bump there
therefore gives

\[
 \int\widetilde\pi^N(\widetilde U_N)_-
 \ge \frac{f_{\min}(D-\kappa)|I||J|}{2\pi^2}\log N-O(1).
\]

This verifies the stated lower bound, and in particular any smaller
positive leading constant is valid for large \(N\). It refutes
\(\int\pi(U_{\rm full})_-\le\epsilon D_\sigma+C_\epsilon(M,M_2)\)
when the latter moment term is uniformly bounded on bounded second-moment
ranges. It does not refute a proposed term that diverges as \(M_2\to0\),
or a bound involving further inverse-spread or temporal information.

## 6. Fixed contrast, selected source rates, and combined derivative

The global upper bound needs its exact logarithmic coefficient. The
local logarithm is at most \(\log N+C\) on the posterior support. For
every fixed velocity, the CDF is valued in \([0,1]\) and has spatial
Lipschitz constant at most \(CN\), by differentiating its three explicit
terms. In the symmetric Hilbert integral, distances below \(1/N\) cost
\(O(1)\). At larger distances the difference of the two CDF values is
at most **one**, and

\[
 \int_{1/N}^{\pi}\frac{\cot(y/2)}{2\pi}\,dy
                    =\frac{\log N}{\pi}+O(1).
\]

Thus \(|H_aF_a(v)|\le\log N/\pi+C\) uniformly in \(a,v\). After
rescaling,

\[
 \widetilde U_N\le(\kappa+2)\log N/\pi+C
\]

on the entire posterior support, with exactly the coefficient claimed
in FQM5. This estimate does not invoke an \(L^\infty\)-boundedness
property of the Hilbert transform.

Take fixed smooth cutoffs \(\chi\) in \(I\), \(\psi\) inside \(J\),
and a velocity cutoff \(\eta\) equal to one near zero and supported in
\((-1/3,1/3)\). For large \(N\),

\[
 a_N(a,v)=\lambda+(\Lambda-\lambda)
              \chi(a)\psi(Na)\eta(v/r_N-B(a))
\]

selects the central branch exactly: the extra rate equals its label
factor on the whole central bump and vanishes on the side bumps. It is
a smooth scalar source rate in \([\lambda,\Lambda]\). Put

\[
 A=\left(\int\chi\,da\right)
              \left(\frac1{2\pi}\int\psi\,d\theta\right)>0,
 \qquad C_{\rm sel}=\frac{f_{\min}(D-\kappa)}{\pi}A.
\]

Periodic averaging gives
\(\int\chi(a)\psi(Na)da=A+O(1/N)\): integrate a bounded periodic
primitive of \(\psi-\bar\psi\) against \(\chi'\). This quantitative
error, stronger than convergence alone, ensures that multiplication
by \(\log N\) still leaves an \(O(1)\) remainder. Therefore

\[
 \int\chi\psi\eta\,\widetilde\pi^N\widetilde U_N
                    =-C_{\rm sel}\log N+O(1).
\]

The baseline weighted integral is at most
\(\lambda M(\kappa+2)\log N/\pi+O(1)\). Every fixed contrast satisfying

\[
 \frac\Lambda\lambda>
       1+\frac{M(\kappa+2)}{\pi C_{\rm sel}}
\]

makes \(\int a_N\widetilde\pi^N\widetilde U_N\) negative of order
\(\log N\). The FQB remainder is uniformly bounded because \(M\) is
fixed and \(M_2\to0\). Thus

\[
 (E_{\rm full})'_{\rm coll}\ge c\log N-C,
 \qquad (E_{\rm full})'_{\rm tr}
                 =-(1+\sigma)D_\sigma(\widetilde\pi^N)\to0
\]

at \(m=1,b=0\). The combined instantaneous derivative tends to positive
infinity. The chosen contrast is finite and fixed before \(N\to\infty\);
it may be large and depend on the fixed duty cycle and \(\sigma\).
There is no claim of this effect at every contrast or of a sharp
threshold. The collapsing velocity scale eventually lies inside any
fixed neighborhood of zero, so the example does not depend on a
periodic velocity domain or distant-velocity artifacts.

## 7. Verdict, limitations, and relation to the other notes

No repair is required for the frozen FQB/FQM proofs. The arguments above
make explicit four details that are terse in the sources: physical
Fourier normalization, the null-set cusp interpretation, uniform
principal-value localization, and the \(O(1/N)\) averaging error. They
support, rather than weaken, the stated conclusions.

The obstruction concerns the original posterior weight \(\pi_a\).
MKQ's bounds use the different Markov--Krein probability density
\(\nu_a=\pi^{-1}e^{L_a}\sin(\pi F_a)\). Those results cannot be
substituted into this source-weighted collision identity. The full
potential here retains the global logarithmic zero mode; the example
therefore does not merely reproduce QZM's relative-potential defect.

The generator in the proved collision statement has bounded jumps and
radius-independent scalar rates. The original research target allows
full stable tails, general radius-dependent measurable kernels, and
requires regularity of actual solutions. Variable mass/mean transport,
regularizer limits in a common actual-law balance, stopping/killing,
and temporal persistence have not been supplied. An arbitrarily large
instantaneous derivative is compatible with bounded endpoints and
arbitrarily short transients. Accordingly this audit accepts a failure
of the proposed instantaneous functional inequalities, not a failure
of any time-integrated occupation estimate or of the target theorem.
