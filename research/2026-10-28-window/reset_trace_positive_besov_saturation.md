# Positive terminal functions saturating the older L2 Besov certificate

Status: proved below; fresh independent audit requested at the end of the active window. This is a terminal-function statement, not a lower bound on actual generator replacement. In particular it is consistent with the stronger vanishing replacement theorem in `counterexample_probe_additive_martingale_vanishing.md` and its arbitrary-prior extension `reset_trace_additive_actual_prior_replacement.md`.

## PBS1. Statement

On the unit circle, there are exponents alpha_m=2^{-m} tending to zero and nonnegative smooth functions g_m such that

\[
0\leq g_m\leq a,\qquad \int_{\mathbb T}g_m=a\alpha_m,
\qquad [g_m]_{C^{\alpha_m}}\leq1,
\qquad \sum_{k\geq0}\|\Delta_k(g_m-\textstyle\int g_m)\|_2\geq c>0. \tag{PBS1.1}
\]

Here a,c are fixed positive constants and the Delta_k are any fixed standard smooth dyadic Fourier decomposition, with its constant mode separated. Constants may depend on that decomposition, not on m. Moreover \(\|g_m\|_2^2\asymp\alpha_m\). The older AMB estimate gives a uniform upper bound for the displayed Besov sum, so its order-one borderline cannot be improved to o(1) using positivity, mass O(alpha), and a bounded C^alpha seminorm alone.

The actual additive martingale replacement nevertheless tends to zero: AMV uses p<2 and gives O(alpha^{1/4}) under these same mass/modulus assumptions. PBS does not claim that its L2 Besov lower bound is attained by any replacement integral.

## PBS2. Disjoint dyadic plateaus

Fix m at least 4, put alpha=2^{-m}, N=2^m and J=2m+N-1. For each j=2m,...,J reserve

\[
n_j=2^{j-2m}
\]

dyadic parent intervals of length \(\ell_j=2^{1-j}\), requiring that every reserved parent, across all levels, be disjoint from all others. Such a reservation exists inductively: previously reserved dyadic intervals are unions of finer parent intervals, and the total planned reserved measure is

\[
\sum_{j=2m}^J n_j\ell_j=2N\alpha^2=2\alpha<1.
\]

At each finer level the free parent slots therefore exceed the slots still needed. Set g_0=a on the left child of every reserved parent and zero on every right child and on the unreserved region. Each level contributes occupied measure alpha^2, so

\[
0\le g_0\le a,\qquad \int g_0=a\alpha.
\]

Let rho be a nonnegative smooth mollifier supported in (-1,1), of integral one, and use periodic convolution to define

\[
\varepsilon=2^{-2J},\qquad g=g_0*\rho_\varepsilon.
\]

Then g is smooth, remains in [0,a], has the same mass, and has Lipschitz constant at most C_rho a/epsilon. Interpolating its oscillation bound a and its Lipschitz bound gives

\[
[g]_{C^\alpha}\le a C_\rho^\alpha\varepsilon^{-\alpha}.
\]

Since alpha J=1+(2m-1)2^{-m}<2, epsilon^{-alpha}<16. Choose the fixed a small enough that this seminorm is at most one for all m. The full C^alpha norm can also be bounded by one by decreasing a further.

## PBS3. A fixed amount of detected energy at every chosen level

Choose a fixed smooth mean-zero function psi supported in (0,1), of L2 norm one, with its positive part supported in (1/8,3/8) and its negative part in (5/8,7/8). Write

\[
c_\psi=\int_0^{1/2}\psi>0.
\]

For each reserved parent P of length ell_j and left endpoint x_P define

\[
\psi_P(x)=\ell_j^{-1/2}\psi((x-x_P)/\ell_j).
\]

All these functions, including ones at different levels, have disjoint supports. They are therefore orthonormal. Since epsilon is smaller than ell_J/8, smoothing does not change g_0 anywhere on these supports. Consequently

\[
\langle g,\psi_P\rangle=a c_\psi\sqrt{\ell_j}.
\]

For the vector of these coefficients at level j, denoted T_jg, this yields

\[
\|T_jg\|_{\ell^2}=a c_\psi\sqrt{n_j\ell_j}
=\sqrt2 a c_\psi\alpha. \tag{PBS3.1}
\]

Summing over the N chosen levels gives the fixed constant \(\sqrt2 a c_\psi\). Orthogonality also gives

\[
\|g\|_2^2\geq\sum_j\|T_jg\|_{\ell^2}^2
=2a^2c_\psi^2\alpha,
\]

while \(\|g\|_2^2\le a\int g=a^2\alpha\).

## PBS4. Direct comparison with smooth Fourier blocks

For a function f_k supported in the kth Fourier annulus (or the fixed low-frequency block),

\[
\|T_j f_k\|_{\ell^2}\le C2^{-|j-k|}\|f_k\|_2. \tag{PBS4.1}
\]

Here is a proof avoiding any wavelet-basis equivalence. When k<=j, mean zero of each psi_P and interval Poincare give

\[
\sum_P|\langle f_k,\psi_P\rangle|^2
\le C\ell_j^2\sum_P\|\partial_x f_k\|_{L^2(P)}^2
\le C2^{2(k-j)}\|f_k\|_2^2,
\]

using disjoint parents and Fourier Bernstein. When k>=j, dualize. For any unit coefficient vector b, put \(q=\sum_Pb_P\psi_P\). Disjoint supports imply

\[
\|\partial_xq\|_2\le C2^j.
\]

An enlarged smooth kth Fourier projector Pi_k equal to one on the Fourier support of f_k satisfies

\[
\|\Pi_k q\|_2\le C2^{-k}\|\partial_xq\|_2
\le C2^{j-k}.
\]

Taking the supremum over b proves the high-frequency part of (PBS4.1). The constant mode is annihilated by every T_j.

Apply (PBS4.1) to the smooth Fourier decomposition of f=g-integral(g), use the triangle inequality, and sum over the selected levels:

\[
\sum_{j=2m}^J\|T_jg\|_{\ell^2}
\le C\sum_{k\ge0}\|\Delta_k f\|_2
\sum_{j=2m}^J2^{-|j-k|}
\le C'\sum_{k\ge0}\|\Delta_k f\|_2.
\]

Equation (PBS3.1) proves (PBS1.1). This also proves that the positivity constraint does not supply a missing o(1) factor in the older L2 Besov certificate. The p<2 argument of AMV is a substantive improvement in the estimate of the actual response, rather than a consequence of an improved universal L2 Besov bound.

## PBS5. Exact scope

This construction concerns smooth periodic terminal velocity functions. It makes no claim of a kinetic sharp-profile family, no claim of a lower bound on an actual occupation integral, and no counterexample to the authoritative Holder target. Under the additive deterministic actual laws covered by AMV/AAP, these same terminal functions satisfy the proved vanishing actual replacement bound. The remaining unrestricted problem requires control for genuinely base-dependent actual kernels and profiles.
