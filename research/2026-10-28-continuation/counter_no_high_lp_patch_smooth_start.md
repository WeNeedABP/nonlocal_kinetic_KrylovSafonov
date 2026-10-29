# The high-Lp patch obstruction survives a smooth compact initial density

Date: 2026-10-28. Author: /root/counterprobe.
Status: strengthening of HLP; independent audit requested.
Read with counter_no_high_lp_patch.md, frozen
448a25a6f758a90e2b65e20e5d66d95ed338e542.
The same actual-law, dimension-one, strict-contrast and target limitations
apply. No L2 obstruction or classical-PDE counterexample is asserted.

## HLS1. Strengthened theorem

The law in HLP1 can be chosen with an initial phase density belonging to
C_c^infinity(R^2), with the SAME explicit threshold
    p_*=1+log(M)/gamma, gamma=m^2/64
as HLP1.1. Its spatial occupation still belongs to L^q((0,1) times R)
for every q<2 and has infinite L^p energy on every nonempty open rectangle
inside (0,1) times (-1,1), simultaneously for every p>p_*.

The improvement uses a Haar-started nonkinetic law instead of a stationary
one, so the rough stationary initial measure of HLP2 is not needed.

## HLS2. A time-dependent Fourier bias from an exactly Haar initial law

Keep a,e,r,M,n_j,k_N,Q_n and m from HLP1--2. Start each finite circle
process at normalized Haar measure. Its generator preserves reflection,
so its Fourier coefficients
    b_(N,k)(u)=E cos(kY_u)
are real, and b_(N,k)(0)=0 for k!=0. The weak generator identity gives
the exact ODE
    b'_(N,k)+a c_sigma |k|^sigma b_(N,k)
      =-(e/2) sum_(j=1)^N Q_(n_j)(k)
                   [b_(N,k+n_j)+b_(N,k-n_j)].               (HLS2.1)

All Fourier coefficients have absolute value at most one. Since the
shells are disjoint, the absolute value of the right side is at most
e c_sigma |k|^sigma. Variation of constants and the zero initial value
give, for every k!=0 and u>=0,
    |b_(N,k)(u)|<=r(1-exp(-a c_sigma |k|^sigma u))<=r.         (HLS2.2)

For j<=N, put k=n_j. The same-index contribution in (HLS2.1) is at most
    -(e/2)n_j^sigma Q(1)(1-r).
All other contributions have absolute value at most e n_j^sigma D_M.
The choice of M therefore implies
    b'_(N,n_j)+a c_sigma n_j^sigma b_(N,n_j)
          <=-a c_sigma n_j^sigma m.
Again using the zero initial value,
    b_(N,n_j)(u)
       <=-m(1-exp(-a c_sigma n_j^sigma u)).                  (HLS2.3)

No mixing-time theorem, invariant measure, Fourier independence, or
positivity of Fourier coefficients was used. These are direct finite
generator ODE inequalities.

## HLS3. Smooth real Haar lift and actual path limit

Choose an even probability eta in C_c^infinity((-1,1)) and put
    h(y)=(1/(2pi)) [1_[-pi,pi] * eta](y).
Then h is a compactly supported smooth probability density, and its
periodization equals 1/(2pi) everywhere. In particular Y_0 with density
h projects to the EXACT Haar measure on the circle.

Start the finite real-increment processes at this SAME h(y)dy. The
uniform stable characteristic bounds and the smooth-test generator-tail
estimate from HLP2 give an actual real path limit with coefficient
k_infinity. Its projection has the limiting Fourier inequalities
(HLS2.2)--(HLS2.3) at every deterministic operational time u. There are
no fixed-time jumps, so these one-time limits follow from path convergence.
Alternatively the limiting generator identity gives (HLS2.1) directly.

Let V_0 have the fixed smooth density g supported in [-1,1], independently
of this entire Y law. The focal construction HLP4 at any T in (0,1) has
initial phase density
    h(x+Tv)g(v),                                             (HLS3.1)
which is smooth and compactly supported. The off-focus spatial density
bound, terminal extension, uniform beta moments, and global L^q bounds
from HLP4 continue to hold verbatim.

## HLS4. Arbitrarily near the original concentration exponent

Fix T in (0,1) and fix any delta in (0,m). Its operational focus time
A_T=T^(1+sigma)/(1+sigma) is strictly positive. By (HLS2.3) there is an
integer j_0=j_0(T,delta) such that
    E[-cos(n_j X_T)]>=delta for every j>=j_0.                 (HLS4.1)

Apply HLP3 to the shifted frequency list
    n_(j_0), n_(j_0+1), ..., n_(j_0+N-1)
with delta in place of m. Dissociation is unchanged. Thus the level sets
    E_N={N^(-1)sum_(j=j_0)^(j_0+N-1)(-cos(n_j y))>=delta/2}
have X_T mass at least theta_delta=delta/(2-delta), and their
ell_N-neighborhoods, where
    ell_N=delta/(8 n_(j_0+N-1)),
have Haar measure at most exp(-gamma_delta N), with
    gamma_delta=delta^2/64.

HLP5--6 now give a translated focal law whose density has infinite
L^p energy on any prescribed rectangle I times U containing the focus
time, whenever
    p>1+log(M)/gamma_delta.                                 (HLS4.2)
The frequency offset affects multiplicative constants in ell_N but
does NOT affect the exponent or the threshold in (HLS4.2).

For a fixed delta one may choose R, kappa and the spatial translation
bounds as in HLP5--6. To keep those bounds uniform across a countable
choice of deltas approaching m, restrict throughout to delta>=m/2.
Then theta_delta is uniformly positive, the stable moments are uniform,
and one fixed R and kappa work. The spatial partition depends on U but
all translations remain bounded independently of T,delta and U inside
(-1,1).

## HLS5. One smooth-started law works for every p above p_*

Choose delta_k increasing to m, with delta_k>=m/2 and delta_k<m.
For each rational rectangle I_j times U_j with closure in
(0,1) times (-1,1), and each positive integer k, construct the translated
focal law of HLS4 with concentration level delta_k and a focus T_j in I_j.
Give all pairs (j,k) strictly positive summable probabilities, for example
2^(-j-k). Conditional on the initial hidden pair run that component.

For any p>p_*, continuity of 64 log(M)/delta^2 gives a k large enough
that p>1+64 log(M)/delta_k^2. That component has infinite p-energy on
I_j times U_j. The positive-mixture argument from HLP7 gives infinite
p-energy for the mixture there. Every open rectangle in the region
contains a rational one, so this proves the simultaneous assertion for
ALL p>p_* with the original threshold.

Each initial component density is
    h(x-b_(j,k)+T_j v)g(v),
where all b_(j,k) are uniformly bounded. These densities have support in
one fixed compact set. For every derivative order their sup norms are
uniformly bounded, since 0<T_j<1, translation does not change derivative
bounds, and h,g are fixed smooth compactly supported functions.
Consequently their positive weighted series and every derivative converge
uniformly. Its sum is a C_c^infinity phase probability density.

The actual stable compensator and the global L^q occupation bound are
preserved under the same mixture exactly as in HLP7. Conditional on the
hidden pair the law is an actual process; in the enlarged filtration its
coefficient is predictable, even and uniformly bounded between lambda and
Lambda. Predictable projection permits the natural filtration as before.
This last step does not claim a state-only Markov coefficient.

## HLS6. Remaining scope limits

Even a smooth compact initial phase density therefore does not guarantee
an open spatial-occupation patch with arbitrary high Lp integrability for
an actual predictable stable kinetic law. The exponent threshold remains
large, and L2 or a small fixed exponent above 2 remains unaddressed.

The finite Fourier dynamics here are separate from the two-branch,
same-Haar, immutable-occupation construction in the older nonkinetic
antecedent. No same-coefficient two-tag kinetic statement and no original
classical sharp failure sequence follows from this single-law example.

