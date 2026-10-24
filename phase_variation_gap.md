# Periodic profile gaps from integrated phase variation

Version PVG1, 2026-10-24. **Complete self-checked candidate; independent review pending.** This is a one-dimensional obstruction to rapid periodic approximate profiles. It allows arbitrary harmonic count and arbitrarily sharp phase transitions. Its additional hypothesis is only an integrated total-variation bound in the normalized phase, on one fixed receiving rectangle. The resulting gap at each fixed oscillation threshold is uniform over all frequencies bounded away from zero. No power modulus as that threshold tends to zero, and no full-target theorem, is claimed.

Dependencies are the one-sided contact energy argument FHG2 in the frozen file finite_harmonic_gap.md, blob c87e9c45d3ef9e5573bce4729663128de0555998, and the actual controlled-jump support construction EP1/HEG4. All new quantitative phase-sampling and bounded-variation steps are proved below. The scalar real realization and energy estimates do not use a finite temporal Fourier degree.

Write sigma=2s in (0,2), a=(1+sigma)/sigma, b=1/sigma and
\[
 B=(aX+V)\partial_X+bV\partial_V.
\]
The extremals use all measurable increment-even coefficients in [lambda,Lambda] against |w|^(-1-sigma).

## PVG1 — Statement and the exact variation hypothesis

Fix a compact K in phase space, omega_min>0, L<infinity and nu>0. Fix the small structural interval I=[-ell,ell] used in the controlled traversals below, and J=[-1,1]. Let
\[
 U(q,z)=W(\omega q,z),\qquad \omega\ge\omega_{\min},
\]
where W is 2pi-periodic in its first variable and |U|<=1 globally. Assume U is C^1 in q,X and C^2 in V locally, with the indicated derivatives continuous, and satisfies globally, almost everywhere,
\[
 \mathcal M^-U-e\le U_q+BU\le\mathcal M^+U+e.             \tag{PVG1.1}
\]
Suppose
\[
 \int_I\int_J\int_0^{2\pi}
             |\partial_\theta W(\theta,x,v)|\,d\theta,dv,dx
 \le L.                                                  \tag{PVG1.2}
\]
Then there is a positive number
\[
 e_*=e_*(K,\nu,L,\omega_{\min},\sigma,\lambda,\Lambda)>0
\]
such that
\[
 \operatorname{osc}_{q\in\mathbb R,\ z\in K}U\ge\nu
 \quad\Longrightarrow\quad e\ge e_*.                    \tag{PVG1.3}
\]
There is no upper frequency bound. In particular the normalized phase derivatives may tend to infinity on ever thinner phase layers while (PVG1.2) stays fixed. A common normalized phase modulus can also be used, but is not needed for this stronger integrated-variation statement.

The hypothesis is invariant under changing the speed at which a given periodic shape is traversed: the theta variation equals its variation over one complete physical q period. It is not an automatic consequence of boundedness. Profiles with unbounded total phase variation remain outside the theorem.

The essential-error sandwich extends pointwise by the same local Hessian, annular dominated convergence, and bounded-tail continuity argument as FHG1. The case nu>2 is vacuous, so below take 0<nu<=2.

## PVG2 — Two actual contact processes and their energy

The following is a restatement of FHG2, without any Fourier-degree assumption. A measurable convex combination of the scalar upper and lower extremizing kernels gives an even coefficient k(q,z,w) in [lambda,Lambda] for which
\[
 \mathcal A U=R,\qquad \mathcal A=-\partial_q-B+L_k,
 \qquad |R|\le e.
\]
For 0<p<min(1,sigma), the function
\[
 \Phi(z)=(1+(X+V)^2+V^2)^{p/2}
\]
satisfies A Phi<=C-cPhi uniformly. Global maxima of U-ePhi and -U-ePhi on the phase circle times all phase space have base points z_+,z_- in a structural compact K_0. Let their phases be q_+,q_- and their U values c_+,c_-. If the compact oscillation is at least nu, then
\[
 c_+-c_-\ge\nu-2e\sup_K\Phi.                            \tag{PVG2.1}
\]

Choose a comparison rectangle containing K_0 and the finite controlled paths specified later. Extend k by lambda outside it and replace k by lambda for |w|<=zeta. For the individual profile choose zeta sufficiently small that the replacement error on the comparison rectangle, uniformly over its phase circle, is at most e. This is possible by the local velocity Hessian bound. The resulting actual process retains the full lambda-stable small-jump baseline and has finitely many additional proposals on finite intervals. Stop it on leaving the comparison rectangle.

For either contact process and every fixed chosen horizon T,
\[
 E\int_0^{T\wedge\tau_R}\Gamma_\zeta(U)(q_t,Z_t)dt
 +E\sup_{t\le T}|U(q_{t\wedge\tau_R},Z_{t\wedge\tau_R})-c_\pm|^2
 \le C_Te.                                               \tag{PVG2.2}
\]
To recall the one-sided-contact point, for the plus process put Y=c_+-U. The global contact inequality gives Y>=-ePhi, even at the exit overshoot, while |Y|<=2 and |E Y|<=2eT. Stopped Lyapunov control then gives E Y^2<=2E|Y|<=C_Te. The identity A Y^2=Gamma-2Y A U and Doob's inequality prove (PVG2.2). Apply the same argument to -U for the minus process. These estimates do not involve U_q, omega, or phase variation.

Set
\[
 g(\theta,x)=\frac12\int_J W(\theta,x,v')\,dv',\qquad
 V_g(x)=\operatorname{Var}_{[0,2\pi]}g(\cdot,x).
\]
Then
\[
 \int_I V_g(x)dx\le L/2.                                 \tag{PVG2.3}
\]
At any controlled base with bounded velocity, full lower ellipticity and Jensen give
\[
 \Gamma_\zeta(U)(q,X,V)
 \ge c_R|U(q,X,V)-g(\omega q,X)|^2.                       \tag{PVG2.4}
\]
Consequently, for any finite collection of controlled monotone passages through I, the sum of squared errors between g at their actual crossing phases and c_+ or c_- has an unconditional expected integral in x bounded by C e. Constants may depend on the selected control schedule and comparison rectangle; they are independent of omega and the microscopic cutoff.

## PVG3 — Almost constant inverse crossing speeds at an arbitrarily large scale

Fix n>=2, S>=1 and 0<eta<=1/(8n). There are finite horizon T, rectangle D_R, and p_0>0, depending only on n,S,eta and structural parameters, such that from every contact base in K_0 and every starting phase the actual process has an event E with probability at least p_0 on which it stays in D_R and makes n designated left-to-right passages through I. Their inverse times t_j(x), j=1,...,n, satisfy
\[
 |t_j'(x)-s_j|\le S\eta\quad\text{a.e.},\qquad
 s_j=S(1+j/n).                                           \tag{PVG3.1}
\]
There are also fixed positive lower and upper bounds for all spatial speeds on the designated passages. The constants do not depend on omega or zeta. The construction is available separately for the plus and minus processes, with independent successful events.

Here are details for the slow traversals needed when S is large. Choose an ideal spatial path which, on traversal j, moves at the exactly constant positive speed u_j=1/s_j through a slightly larger interval than I. Return between traversals with a fixed negative spatial speed. For a prescribed piecewise smooth position path x_0(t), define
\[
 v_0(t)=-a x_0(t)-x_0'(t).
\]
Then the first OU equation x_0'=-(a x_0+v_0) holds exactly. The second equation v_0'=-b v_0+h(t) is enforced by a bounded piecewise continuous deterministic control h, together with finitely many jumps at changes of spatial speed. All positions and velocities stay in a fixed compact rectangle. The duration is finite, of order at most C n(S+1), apart from a fixed initial support stage.

Approximate the continuous control h(t)dt by finitely many deterministic velocity jumps on a sufficiently fine fixed partition. Variation of constants for the linear OU system makes the uniform path error as small as desired. In particular choose it much smaller than eta/S. This preserves endpoint-covering margins and ensures that every designated spatial speed differs from u_j by at most c eta/S. Since u_j lies between 1/(2S) and 1/S, the elementary reciprocal estimate then gives (PVG3.1), after decreasing c. Zero control increments are omitted; all remaining prescribed marks form a finite list away from zero. Small independent neighborhoods of their times and marks preserve all strict margins. A preliminary fixed support construction reaches the initial neighborhood from every point of K_0 with a uniform positive probability.

As in EP1/HEG, prescribe those finitely many large upper proposals with acceptance marks in the guaranteed lambda component and exclude all other proposals above a fixed small threshold r. Conditional on the complete independent large-proposal configuration, the smaller accepted increments remain an even martingale. Their maximal OU convolution error has second moment at most C Lambda T r^(2-sigma). Choose r small enough that the conditional probability of exceeding the selected path-error margin is at most one half. This proves the asserted event and inverse-speed bounds for the actual process, including a full stable baseline below zeta.

The positive event probability is quantitative. Once a finite control list has J nonzero marks, disjoint time windows of lengths at least h_*, mark windows of lengths at least w_*, and mark magnitudes at most A_*, all strictly above r, its large-proposal contribution is at least
\[
 \exp(-C_\sigma\Lambda T r^{-\sigma})
       (c_\sigma\lambda h_*w_* A_*^{-1-\sigma})^J.       \tag{PVG3.2}
\]
Multiply by one half for the small-martingale event and by the positive initial support probability. These quantities are fixed constructively by the selected tolerances. A simple usable choice for r is any sufficiently small value satisfying C Lambda T r^(2-sigma)<=c times the square of the path margin. No uniform lower bound as n,S increase is being claimed.

## PVG4 — Fourier control of the empirical crossing phases

For a successful path define the probability measure on the phase circle
\[
 \mu_x=\frac1n\sum_{j=1}^n
       \delta_{\omega(q_{\rm start}-t_j(x))\ {
m mod}\ 2\pi}.
\]
For an integer m>=1 its Fourier coefficient has the pathwise estimate
\[
 \int_I|\widehat\mu_x(m)|^2dx
 \le \frac{|I|}{n}
       +C\frac{\log(n+1)}{m\omega S}
       +C\eta|I|\log(n+1).                              \tag{PVG4.1}
\]
To prove it, expand the squared sum. The diagonal terms give |I|/n. For j>l let H=t_j-t_l and c=s_j-s_l=S(j-l)/n. Equation (PVG3.1) gives
\[
 |H'-c|\le2S\eta\le c/2.
\]
Thus H is bi-Lipschitz and increasing. After h=H(x), its inverse derivative J(h) satisfies
\[
 |J(h)-1/c|\le C S\eta/c^2.
\]
The constant part of the oscillatory integral has magnitude at most 2/(m omega c), and the error part at most C S eta |I|/c. Therefore
\[
 \left|\int_I e^{im\omega(t_j(x)-t_l(x))}dx\right|
 \le\frac{C n}{m\omega S(j-l)}
       +\frac{C\eta n|I|}{j-l}.
\]
Summing the harmonic series over all pairs and dividing by n^2 proves (PVG4.1). This argument differentiates no coefficient or random path velocity. It uses only the almost-everywhere inverse-speed bound. Arbitrarily oscillatory errors in H' are permitted.

In particular, if
\[
 \eta\le\frac{c}{n\log(n+1)},\qquad
 S\ge\max\left\{1,\frac{C n\log(n+1)}{\omega_{\min}|I|}\right\},
                                                               \tag{PVG4.2}
\]
then, after fixing structural numerical constants,
\[
 \int_I|\widehat\mu_x(m)|^2dx\le C|I|/n
 \quad\text{for every integer }m\ge1.                    \tag{PVG4.3}
\]
The choice of S is precisely why no upper frequency bound or low-frequency separate theorem is required.

## PVG5 — Elementary discrepancy and bounded-variation comparison

For a circle probability measure mu define its star discrepancy relative to normalized Haar measure H by
\[
 D(\mu)=\sup_{0\le\theta\le2\pi}
       |\mu([0,\theta])-\theta/(2\pi)|.
\]
Endpoint conventions do not affect any comparison with continuous functions below. For M>=2,
\[
 D(\mu)\le C\sqrt{\frac{\log(M+1)}M}
       +C\sum_{m=1}^M\frac{|\widehat\mu(m)|}{m}.          \tag{PVG5.1}
\]
Here is a direct approximation proof, included to avoid relying on an unstated discrepancy theorem. For any arc, use upper and lower continuous piecewise linear approximations to its indicator, differing from the indicator only within distance h of its endpoints, with values in [0,1], Lipschitz constant at most C/h, and total variation at most C. Their Haar integrals differ from the arc length by at most C h. Convolve each with the Fejer kernel of degree M. Its first circular moment is at most C log(M+1)/M, so the uniform convolution error is at most C log(M+1)/(hM). Add or subtract that constant error to retain the pointwise upper/lower bounds. Their nonzero Fourier coefficients have magnitude at most C/m, by integration by parts against their variation measures. Evaluating the resulting trigonometric polynomials against mu-H gives
\[
 D(\mu)\le C\left[h+\frac{\log(M+1)}{hM}
                     +\sum_{m=1}^M\frac{|\widehat\mu(m)|}{m}\right].
\]
Choose h comparable to sqrt(log(M+1)/M), with harmless adjustment when this is not small. The argument works uniformly for all arcs and hence proves (PVG5.1).

Combining (PVG4.3), weighted Cauchy--Schwarz, and (PVG5.1) gives the pathwise bound
\[
 \int_I D(\mu_x)^2dx
 \le C|I|\left[\frac{\log(M+1)}M
                         +\frac{\log(M+1)^2}{n}\right].  \tag{PVG5.2}
\]
For every continuous periodic function h of bounded variation, Stieltjes integration by parts gives
\[
 \left|\int h\,d\mu-\int h\,dH\right|
 \le\operatorname{Var}(h)D(\mu).                         \tag{PVG5.3}
\]
One may first check this for smooth h, with primitive mu([0,theta])-theta/(2pi), and then approximate a continuous BV function. In the present application h=g(.,x) is smooth, so no atom-versus-jump convention arises.

## PVG6 — Explicit parameter selection and the gap

Let
\[
 V_*=1+8L/|I|,
 \qquad d_* =\min\{1/16,\nu/(32 V_*)\}.
\]
By (PVG2.3), the deterministic set where V_g(x)>V_* has measure at most |I|/16. Choose M>=2 so large that
\[
 C\log(M+1)/M\le d_*^2/128,
\]
and then n>=2 so large that
\[
 C\log(M+1)^2/n\le d_*^2/128.
\]
Here C is a numerical upper constant sufficient for (PVG5.2). For example a sufficiently large multiple of d_*^(-4) is a usable M, followed by a sufficiently large multiple of d_*^(-2)log(M+1)^2 for n. Choose eta and S as in (PVG4.2), reducing eta further to satisfy (PVG3.1). Construct the actual plus and minus crossing events by PVG3, independently.

For each successful path, (PVG5.2) and Chebyshev give
\[
 |\{x:D(\mu_x)>d_*\}|\le |I|/16,
\]
after increasing the displayed choices by fixed numerical factors if needed. On the intersection of the two successful events, exclude the two discrepancy bad sets and the deterministic high-variation set. Their union has measure at most 3|I|/16. Thus the remaining set G has measure at least |I|/2, and on G, for either sign,
\[
 \left|\frac1n\sum_{j=1}^n
       g(\omega(q_\pm-t_{\pm,j}(x)),x)
       -\bar g(x)\right|
 \le V_*d_*\le\nu/32,
 \qquad \bar g(x)=\int g(\theta,x)dH(\theta).             \tag{PVG6.1}
\]
The bad sets and G may depend on the actual paths. Their pathwise measure bounds are what is used; no conditional compensator or independence of G is assumed.

Restrict first to
\[
 e\le e_0:=\min\{1,\nu/[8(1+\sup_K\Phi)]\}.
\]
Equation (PVG2.1) then gives c_+-c_->=3nu/4. For every x in G, (PVG6.1) yields
\[
 \nu/2\le
 \frac1n\sum_j|g(\omega(q_+-t_{+,j}(x)),x)-c_+|
 +\frac1n\sum_j|g(\omega(q_--t_{-,j}(x)),x)-c_-|.
\]
Square, use Jensen for the averages, and integrate over G. The left side is at least c nu^2|I|. On the right enlarge G to I. Taking expectations restricted to both successful events, independence gives the lower bound c nu^2|I|p_0^2 on the left. On the right drop one event indicator at a time and use (PVG2.2)--(PVG2.4), coarea along the designated crossings, and their speed upper bound. This gives a finite constant C_E, determined by the selected horizon and comparison rectangle, such that
\[
 c\nu^2|I|p_0^2\le C_Ee.                                \tag{PVG6.2}
\]
Thus one valid quantitative definition is
\[
 e_* =\min\left\{e_0,
                  \frac{c\nu^2|I|p_0^2}{C_E}\right\}>0, \tag{PVG6.3}
\]
with M,n,eta,S chosen by the explicit preceding inequalities, p_0 bounded constructively by (PVG3.2) and the initial support event, and C_E furnished by the stopped Lyapunov, martingale, and fixed-rectangle lower-kernel estimates. All these choices precede the profile-specific microscopic cutoff. They depend on the displayed theorem parameters, and not on omega>=omega_min, individual spatial derivatives, or the sharpness of phase transitions.

This proves (PVG1.3). The zero-error case follows by applying the argument with every positive error.

## Exact implications and remaining limitation

This result excludes a fixed-oscillation rapid periodic approximate-profile family whenever its integrated variation over one normalized phase cycle stays bounded. In particular, replacing a fixed trigonometric shape by narrower and narrower pulses with a bounded number of up/down excursions cannot by itself evade the gap. The theorem does not require those pulses to have a uniform phase modulus of continuity.

The constants involve a finite but increasingly long controlled schedule as nu decreases or L increases. No power lower bound e_*>=c nu^kappa has been proved. Hence the theorem alone does not exclude every family with compact oscillation tending to zero more slowly than any power of its defect. It also leaves open families whose integrated normalized phase variation tends to infinity. The full time-dependent kinetic Holder target remains unresolved, in every dimension covered by that target.
