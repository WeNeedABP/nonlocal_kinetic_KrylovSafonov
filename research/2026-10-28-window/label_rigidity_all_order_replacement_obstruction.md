# Frequency dilation extends the actual L1 replacement obstruction to all orders

Date: 2026-10-28. Author: `/root/label_rigidity`, from the frequency-dilation
argument proposed by `/root/mixed_current`; independently reconstructed
here. Status: complete corollary; fresh audit requested.

The frozen LRO proof and its earlier corollaries are unchanged. This
note removes their restriction sigma>1 by changing the smooth test
family, not the actual coefficient or law.

## ARO1. Kernel and multiplier facts valid for every order

Fix dimension one, ANY 0<sigma<2, and lambda<Lambda. Choose exactly LRO2's
kernel k(w)=a+b cos(tau log|w|). Its absolutely convergent Mellin integral
C(tau) is continuous at zero for every such sigma, so tau can be chosen
with C(tau)!=0. Let P=2pi/tau. The actual and unit-isotropic symbols give

    m(n)=C_sigma |n|^sigma/psi(n)=M(log|n|), n!=0,

where M is bounded, positive, smooth, P-periodic and nonconstant.
LRO3's Cesaro proof has no sigma>1 restriction. Thus m is not the Fourier
coefficient sequence of a finite measure. In particular, with f_N the
mean-zero Fejer kernel from LRO,

    H_N=m(D)f_N,       sup_N ||H_N||L1=infinity.          (ARO1.1)

The earlier restriction occurred only when bounding the inverse tests
sum_n n^(-sigma). The following dilation supplies the missing factor.

## ARO2. Place each finite test at a much higher equivalent logarithmic phase

Fix 0<beta<min(1,sigma). For each Fejer index N choose an integer n_N
nearest to exp(j_N P), with j_N arbitrarily large. Then

    |log n_N-j_N P|<=C/n_N,
    sup_(l>=1)|m(n_N l)-m(l)|<=C/n_N.                  (ARO2.1)

The second inequality follows from periodicity and the uniform bound
on M'. Define the real smooth trigonometric polynomial G_N by frequencies
n_N l only:

    G_hat_N(n_N l)=-f_hat_N(l)/psi(n_N l), 0<|l|<=N,

and all other coefficients zero. Then

    L_k G_N(v)=f_N(n_N v) exactly,
    ||f_N(n_N .)||L1=||f_N||L1<=2.                    (ARO2.2)

Multiplication by the positive integer n_N preserves Haar measure on
the circle. The symbol lower bound gives

    sum |G_hat_N|<=C n_N^(-sigma) sum_(l=1)^N l^(-sigma),
    [G_N]_(C^beta)<=C n_N^(beta-sigma)
                                  sum_(l=1)^N l^(beta-sigma).       (ARO2.3)

For each finite N both right sides can be made at most one by increasing
j_N, because beta<sigma. This also gives a uniform supremum bound.
The Fourier estimate uses |exp(i n_N l h)-1|<=C_beta |n_N l h|^beta,
so it controls the global real-line Holder seminorm of the periodic test.

Meanwhile the unit-isotropic output differs from H_N(n_N v) in supremum
norm by at most C N/n_N, using (ARO2.1) term by term. Impose also
C N/n_N<=1. All three requirements are compatible by increasing j_N.
Hence

    ||L_1 G_N||L1>=||H_N||L1-1,                       (ARO2.4)

which is unbounded, even though the inverse tests and their fixed-beta
Holder seminorms are uniformly bounded for EVERY sigma in (0,2).

## ARO3. Actual-law consequences and adaptive scalar references

Use ONE additive actual law with this fixed k, initial V uniform on
[-pi,pi), X_0=0 and X'=V. The velocity path is cadlag and its time
integral exists pathwise for all sigma. Haar velocity modulo 2pi is
preserved. For sigma<=1 no finite first moment of the full-tail velocity
is asserted or needed; the stated symmetric-truncation characteristics
and the bounded-test martingale formulas are valid.

Set b_(alpha,N)=alpha(C+G_N), with C fixed so it is nonnegative. For
small alpha<=beta it lies in [0,1], has supremum and C^alpha seminorm
O(alpha), actual source variation <=2T alpha, and actual jump energy
O(T alpha^2). The last assertion follows from the exact Haar identity
int Gamma_k G_N=-2 int G_N L_k G_N and (ARO2.2)--(ARO2.3).

For ANY predictable scalar reference c_t in a fixed interval
0<c_-<=c_t<=c_+,

    E int_0^T |(c_t L_1-L_k)b_(alpha,N)(V_t)|dt
       >=alpha T[c_- (||H_N||L1-1)-2].                (ARO3.1)

This is the same pointwise inequality as ASR; no independence of c_t
and V_t is required. Given alpha_j decreasing to zero and any desired
divergent lower bound A_j, first select a Fejer index N with sufficiently
large ||H_N||L1, then select its much larger frequency multiplier n_N.
Thus the replacement error can diverge arbitrarily while all the listed
actual one-color budgets vanish, for EVERY order 0<sigma<2.

## ARO4. Genuine bounded-jump version

The same all-order construction works after truncating both actual and
scalar comparison kernels to |w|<=R_0. Their positive symbols satisfy

    psi_R(n)=psi(n)+O(1),
    psi_(0,R)(n)=C_sigma |n|^sigma+O(1),
    psi_R(n)>=c_R |n|^sigma, n!=0.

Consequently m_R(n)=psi_(0,R)(n)/psi_R(n) differs from M(log|n|) by
O(|n|^(-sigma)). Define G_(N,R) by the inverse truncated symbol at
the dilated frequencies. Its source and uniform bounds are as above.
The comparison output differs from the FULL multiplier test H_N(n_N v)
by at most

    C N/n_N+C n_N^(-sigma) sum_(l=1)^N l^(-sigma).

Choose j_N still larger to make this at most one. This step does not
mistakenly claim that the truncated multiplier is exactly log-periodic.
It uses only its controlled high-frequency asymptotics. The same lower
bound and divergent replacement conclusion follow.

This bounded-jump actual velocity is an L2 martingale with all finite
moments and a strictly positive finite quadratic variation rate for
every sigma in (0,2). Thus the all-order obstruction also retains the
positive quadratic source used by the rank and covariance approaches.

## ARO5. Exact limitations, including true martingality

The fields stay inside [0,1] and have a small actual source, but are NOT
shown to be the clipping of an exact underlying sharp-profile martingale.
There is no nontrivial initial tag or pair of sharp anchors. The actual
source is small in law-weighted L1, while its pointwise L_infinity norm
can be arbitrarily large. The unrestricted classical target is therefore
not refuted. An increment-dependent reference equal to the deterministic
k still gives zero error.

The exact-martingale calibration also extends to this dilated family.
For U(t,v)=alpha(C+P_(T-t)G_N(v)), the process U(t,V_t) is a true bounded
martingale. Since (ARO2.3) bounds the SUM of absolute Fourier coefficients,
the time-integrated comparison is bounded by

    C alpha sum |G_hat_N|<=C alpha,

using int_0^T exp(-s psi(n))ds<=1/psi(n), exactly as in RMC. The same
holds for the truncated symbols. Thus exploiting the exact pre-clipping
martingale or the sharp two-anchor structure remains a distinct possible
route; the all-order extension defeats only an estimate based on the
listed source/energy/modulus budgets alone.
