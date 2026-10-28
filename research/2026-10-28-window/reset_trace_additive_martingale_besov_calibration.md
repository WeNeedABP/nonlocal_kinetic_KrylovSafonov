# Additive exact martingales: a Besov replacement bound and its borderline scale

Date: 2026-10-28. Author: `/root/reset_trace`. Status: proved additive
calibration; independent audit requested. No variable-coefficient or
two-anchor replacement theorem is asserted.

Post-audit update: the proof below was independently audited at blob
`d4fa5142743cb474f3aca03a9bcbd4880eadfda4` in
`counterexample_probe_additive_besov_audit.md`. Its O(1) sharp-color
conclusion is only the limitation of this L2 certificate. The later
`counterexample_probe_additive_martingale_vanishing.md` (AMV), independently
audited in `reset_trace_additive_vanishing_audit.md`, uses 1<p<2 to prove
O(alpha^(1/4)) actual replacement in the same additive Haar class.
All inequalities below remain valid; nonvanishing actual replacement
is not implied by the L2 borderline.

## AMB1. Actual law and the comparison being estimated

Fix d>=1, 0<sigma<2, and one deterministic increment-even actual Levy
multiplier k(w) between positive stable bounds. Its characteristic symbol
on integer frequencies obeys

    c |n|^sigma <= psi(n) <= C |n|^sigma,  n!=0.       (AMB1.1)

Let V_t=V_0+L_t on R^d, take V_0 uniform on a fundamental cube of the
torus T^d, independently of L, and put X_t=X_0+int_0^t V_s ds. This
is ONE actual kinetic law with compact initial velocity support. Velocity
modulo the torus is Haar distributed at EVERY physical time. All norms
below use normalized Haar measure. The position coordinate does not
enter the comparison field in this calibration.

For a smooth periodic terminal function g define

    U(t,v)=P_(T-t)g(v),

where P has Fourier multiplier exp(-s psi(n)). Then U(t,V_t) is the
true conditional-expectation martingale of g(V_T). Let c_t be ANY
predictable scalar with |c_t|<=c_+, possibly depending on the state,
history and g. Let L_1 be the unit isotropic stable generator. We estimate

    E int_0^T |(c_t L_1-L_k)U(t,V_t)|dt.              (AMB1.2)

Its constants may depend on the stable parameters and c_+. No regularity
or derivative of c_t is used. The same proof applies after a fixed large-
jump truncation, using its comparable nonzero integer-frequency symbols;
the constants may then depend on the retained radius.

## AMB2. A genuine actual-law B^0_(2,1) bound

Choose a smooth inhomogeneous Fourier Littlewood--Paley partition on
the torus, with nonconstant blocks Delta_j, j>=0. Their frequencies
are comparable to 2^j (with the finitely many lowest nonzero frequencies
in Delta_0); their supports have bounded overlap. The constant mode is
annihilated by both generators. Write a_j=||Delta_j g||_2.

By Parseval and AMB1.1,

    ||L_k P_s Delta_j g||_2
       +||L_1 P_s Delta_j g||_2
       <=C 2^(j sigma) exp(-c s 2^(j sigma)) a_j.     (AMB2.1)

At the actual state, first use the pointwise bound

    |(c_t L_1-L_k)P_s g|
      <=c_+|L_1P_sg|+|L_kP_sg|.

Only THEN take expectation. Haar stationarity makes the right side's
expectation its Haar L1 norm, which is at most its L2 norm. Triangular
summation of the frequency blocks, AMB2.1, and s=T-t give

    E int_0^T |(c_t L_1-L_k)U(t,V_t)|dt
      <=C sum_(j>=0) a_j
      = C ||g-mean(g)||_(B^0_(2,1)).                 (AMB2.2)

Indeed int_0^T 2^(j sigma)exp(-c s2^(j sigma))ds<=C uniformly in j.
This does not invoke any L1 multiplier theorem: L2 spectral bounds are
the only multiplier input. It is intentionally B^0_(2,1), not an
unproved B^0_(1,1) estimate. Smooth tests suffice; whenever the displayed
Besov sum is finite, truncation and the same estimate also justify
the passage from finite Fourier sums.

More generally, if the initial velocity modulo the torus has density
at most D relative to Haar, its later densities have the same bound by
additive convolution. Cauchy gives E|F(V_t)|<=sqrt(D)||F||_2, so AMB2.2
holds with an explicit sqrt(D) factor. In that extension, small ACTUAL
terminal color error does not by itself imply a small HAAR norm without
an additional lower density bound. The estimates below therefore retain
their stated Haar hypotheses; no measure is silently substituted.

## AMB3. A color-L1 and sharp-modulus estimate

Fix 0<alpha<=alpha_0<1 and a constant color i. Put

    m=||g-i||_1,       K=[g]_(C^alpha(T^d)).

All constants in this section are uniform as alpha decreases to zero.
If K=0 all nonconstant blocks vanish. Otherwise the key tail estimate is

    sum_(j>=J) a_j^2 <= C m K 2^(-alpha J), J>=0.     (AMB3.1)

Here is a direct proof. Subtract i, and let S_J be a smooth Fourier
low-pass convolution, equal to one on frequencies <=2^J and zero above
a fixed multiple of 2^J. Its kernels have uniformly bounded L1 norms,
total mass one, and uniformly bounded scaled alpha moments. Hence

    ||g-S_Jg||_1<=C m,
    ||g-S_Jg||_infinity<=C K 2^(-alpha J).

The second estimate follows by integrating the Hölder increment against
the convolution kernel. Its constant is uniform for 0<alpha<=alpha_0
because the rescaled kernel is Schwartz. Multiplying the two estimates
bounds ||g-S_Jg||_2^2. Parseval and the separated Fourier supports give
AMB3.1 with a fixed index shift, absorbed into C. The finitely many
lowest blocks are handled by

    ||g-mean(g)||_1<=2m,
    ||g-mean(g)||_infinity<=C K.

The squared tail estimate is stronger than merely bounding each a_j
separately; that distinction saves a factor of sqrt(alpha).

Let N=ceil(1/alpha) and group the blocks into consecutive packets of N
indices. Cauchy on the ell-th packet and AMB3.1 at its first index give

    sum_(ell N<=j<(ell+1)N) a_j
      <=sqrt(N) [sum_(j>=ell N) a_j^2]^(1/2)
      <=C sqrt(m K/alpha) 2^(-ell/2).

Summing the geometric series and using AMB2.2 proves

    E int_0^T |(c_t L_1-L_k)U(t,V_t)|dt
                         <=C sqrt(m K/alpha).         (AMB3.2)

Under the actual Haar law, m is exactly E|g(V_T)-i|. Semigroup contraction
also preserves this color-L1 budget at earlier times, and preserves K.
If g-i lies in a fixed bounded range, the martingale's full jump energy
is at most E|g(V_T)-i|^2<=C m. Thus the estimate is directly calibrated
to genuine small color and energy budgets of an exact martingale.

## AMB4. What an L2 budget alone yields

For comparison put e=||g-mean(g)||_2. Parseval and Cauchy imply for J>=1

    sum_(j<J) a_j<=C e sqrt(J).                       (AMB4.1)

The low-pass approximation also gives the squared tail estimate
sum_(j>=J)a_j^2<=C K^2 2^(-2alpha J), by its L-infinity estimate alone.
The same packets of ceil(1/alpha) indices therefore give

    sum_(j>=J) a_j<=C K alpha^(-1/2)2^(-alpha J).

Consequently

    replacement <=C inf_(J>=1)
           [e sqrt(J)+K alpha^(-1/2)2^(-alpha J)].     (AMB4.2)

For e>0, choosing J of order
`1+alpha^(-1) log_+(K/e)` gives the explicit convenient upper bound

    replacement <=C e alpha^(-1/2)
                       [1+sqrt(log_+(K/e))].         (AMB4.3)

If K/e is bounded, take J of order 1/alpha instead; the same displayed
bound holds. The constant-mode case e=0 has zero replacement. These
are upper bounds, not lower obstructions or claims of optimality.

## AMB5. The actual borderline and the remaining debt

At the sharp near-binary scale suggested by MRP, m=O(alpha) but the
sharp C^alpha seminorm K is only O(1). AMB3.2 then gives a uniform O(1)
replacement bound. It does NOT give o(1). The source of the borderline
is explicit: each packet contains about 1/alpha logarithmic frequency
bands, and the available color/energy size pays their square-sum but
not a vanishing sum.

If one additionally has K=O(alpha), as for the one-color small-modulus
fields in LRO/RMC, AMB3.2 gives O(sqrt(alpha)). The explicit Fejer/Wiener
family in RMC has the stronger O(alpha) estimate because its absolute
Fourier coefficients are uniformly summable before color scaling.
An L2-square budget e^2=O(alpha) and K=O(1), without the L1 color input,
gives only O(sqrt(log(1/alpha))) from AMB4.3.

The inequalities do not establish nonvanishing replacement for a true
sharp family. They identify the exact unpaid improvement: an extra
vanishing factor in the sum of the active frequency-band contributions,
or stronger coupling of the actual color mass to its sharp modulus.
Nor do these additive estimates prove analogous variable-coefficient
semigroup bounds; there is no shared Fourier multiplier in that setting.
The full ancient two-anchor constraints have not been used here. They
remain possible additional inputs beyond this scoped calibration.

The additional gain just described has subsequently been obtained for
the additive class by AMV's Lp square-function estimate, and extended
to arbitrary initial laws and deterministic time dependence in
`reset_trace_additive_actual_prior_replacement.md`. Thus the remaining
unrestricted debt is the extension to non-additive kinetic profile laws,
not an unresolved additive Haar borderline.
