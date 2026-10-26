# Focused primary-source check for the exact nonlocal target

Checked 2026-10-26, ending 19:56 UTC, by `/root/assignment_coupling`.
Scope: the complete target in `launch_message.txt`, with arbitrary measurable
increment-even kernels. This is a theorem-interface check, not an audit of the
papers' full proofs or a claim that the literature search is exhaustive.
The earlier `source_checks.md`, `primary_source_recheck.md`, and
`source_refresh_20261026.md` were consulted to avoid repeating their local
Hao--Zhang, Aleksandrov, Fourier-cancellation, and integral-ABP investigations.

## SRC1. Previously inaccessible October 2026 fundamental-solution paper

Pascal Auscher and Lukas Niebel, *Existence and upper bounds of fundamental
solutions to kinetic equations with rough non-local diffusion*,
[arXiv:2610.06214v2](https://arxiv.org/pdf/2610.06214v2), 7 October 2026.
The indexed primary PDF became accessible during this check; its complete
assumption (1.3) and Theorem 1.1, pages 1--2, were read. Its kernel is measurable
and satisfies

\[
\lambda_k|v-v'|^{-d-2\beta}
\le k(t,x,v,v')=k(t,x,v',v)
\le\Lambda_k|v-v'|^{-d-2\beta},\qquad 0<\beta<1.
\]

The global fundamental solution has a nonnegative measurable kernel bounded
by a universal kinetic profile at scales
\(x\sim\tau^{1+1/(2\beta)}\), \(v\sim\tau^{1/(2\beta)}\), with prefactor
\(\tau^{-d-d/\beta}\). The constant depends only on
\(d,\beta,\lambda_k,\Lambda_k\). The stated theorem supplies upper bounds,
not an unrestricted nondivergence Hölder theorem. The introduction's proof
outline uses anisotropic Nash inequalities, operator-norm iteration, Davies
weights, and a small-jump decomposition with a loss potential. Pair symmetry
is explicit and cannot be replaced by the target's increment evenness.
Thus this resolves the earlier source-access uncertainty, without closing
the target. Version 2 lists both authors.

## SRC2. Recent nonlocal DGNM result still assumes pair symmetry

Francesca Anceschi, Giampiero Palatucci, Mirco Piccinini,
*De Giorgi--Nash--Moser theory for kinetic equations with nonlocal diffusions*,
[author-hosted current PDF](https://cvgmt.sns.it/media/doc/paper/6687/APP25_Nonlocal-kinetic-DGNM.pdf).
Inspected the introduction, (1.1)--(1.3), Theorem 1.5 and Remark 1.6.
The measurable stable-comparable kernel is symmetric in its two velocity
arguments. The strong Harnack statement concerns a globally nonnegative weak
solution with zero source and a velocity tail locally in \(L^p_{t,x}\),
\(p>N_s/(2s)\); its bound retains a tail term. The Hölder corollary combines
local boundedness with the existing weak Harnack theorem. Boundedness in the
target would handle tail summability, but does not supply pair symmetry.

## SRC3. Boltzmann nondivergence is accompanied by extra cancellation

Amélie Loher, *Semi-local behaviour of non-local hypoelliptic equations:
Boltzmann*, [arXiv:2409.02903v2](https://arxiv.org/html/2409.02903v2),
15 January 2025. Inspected Theorem 1.1, Definition 2.1, and (2.1)--(2.7).
Theorem 1.1 assumes a global nonnegative Boltzmann solution with the specified
cross section, \(0\le\gamma+2s\le2\), uniform positive lower/upper mass,
energy and entropy bounds; for \(\gamma\le0\), arbitrarily high polynomial
initial decay is also required. Definition 2.1 includes smooth classical
solutions, rapid velocity decay and spatial periodicity.

The relevant abstract kernel class has coercivity and averaged upper bounds,
zeroth antisymmetric cancellation (2.5), first-moment cancellation (2.6)
when \(s\ge1/2\), and the additional condition

\[
\sup_{v\in B_r}\int_{B_r}
\frac{|K(v,w)-K(w,v)|^2}{K(v,w)+K(w,v)}\,dw
\le\mu_0 r^{2(\alpha-s)},\qquad \alpha>s. \tag{SRC3.1}
\]

Increment evenness is discussed separately and does not imply these
conditions. The paper obtains (SRC3.1) using already available regularity of
the underlying Boltzmann solution. This is not an input available for an
arbitrary measurable target kernel. The additional global equation and
kernel conditions prevent a direct target application.

## SRC4. One-dimensional stationary local result

Yuzhe Zhu, *Stationary kinetic Krylov--Safonov estimates in space dimension
one*, [arXiv:2608.31158v1](https://arxiv.org/html/2608.31158v1),
31 August 2026. Theorem 1.1 assumes a classical solution of
\(v f_x=a(x,v)f_{vv}\), \(\Lambda^{-1}\le a\le\Lambda\), and proves
\(\|f\|_{C^\alpha(Q_1)}\le C\|f\|_{L^\infty(Q_2)}\), where
\(Q_r=\{|x|<r^3,|v|<r\}\), with universal constants.
The proof uses ordinary parabolic Harnack with \(x\) as time away from
\(v=0\), then an explicit Gaussian barrier in an artificial time variable
to cross the zero-velocity region. Its assumptions and mechanism are local,
stationary, and one-dimensional. They supply no arbitrary-dimensional
time-dependent nonlocal theorem. The repository has already investigated
the corresponding stationary and barrier routes.

## SRC5. Direct quantitative obstruction to the lower-order reduction

The following calculation is independent of the sources. It isolates the
failure of (SRC3.1), even for smooth target-admissible coefficients with fixed
ellipticity constants. Write \(\sigma=2s\), fix \(\lambda<\Lambda\), and
choose a smooth \(\phi:\mathbb R\to[0,1]\) equal to zero on
\(( -\infty,-1]\) and one on \([1,\infty)\). Set

\[
a_n(v)=\lambda+(\Lambda-\lambda)\phi(nv_1),\qquad
K_n(v,w)=a_n(v)|v-w|^{-d-\sigma}.
\]

Every \(K_n\) has the target's fixed stable bounds and increment evenness.
Take \(v_n=(2/n,0,\ldots,0)\) and
\(E_n=\{w:-3/n<w_1<-2/n,\ |w_j|<1/n\ (j\ge2)\}\).
For any fixed \(r>0\), both lie in \(B_r\) once \(n\) is large. On \(E_n\),
\(a_n(v_n)=\Lambda\), \(a_n(w)=\lambda\),
\(4/n<|v_n-w|\le C_d/n\), and \(|E_n|=2^{d-1}n^{-d}\). Consequently

\[
\int_{B_r}\frac{|K_n(v_n,w)-K_n(w,v_n)|^2}
 {K_n(v_n,w)+K_n(w,v_n)}\,dw
\ge c_{d,\sigma}\frac{(\Lambda-\lambda)^2}{\Lambda+\lambda}n^\sigma.
\]

Thus no uniform constant in (SRC3.1), even at one fixed radius, follows from
the target hypotheses. The failure is quantitative and persists for smooth
coefficients; it is not an issue with choosing values on a null set. For a
single discontinuous coefficient with a planar jump, the corresponding
supremum is infinite. This does not disprove the target estimate.

## Research consequence

No checked theorem in this focused refresh closes the target. In particular,
the newly accessible October fundamental-solution theorem does not remove
the symmetry obstruction. A useful analytic transfer would have to control
the nondivergent energy defect by something other than a universally bounded
lower-order antisymmetric form, or avoid that energy reduction. The active
unconditional-clock/current calculation does exactly pose a different
obligation; its arbitrary-prior signed-current bound remains unresolved.
