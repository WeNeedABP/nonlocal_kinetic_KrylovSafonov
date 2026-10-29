# Euclidean actual-law shell recursion and spatial occupation overlap

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: Euclidean extension of the saved LAR argument, author checked;
independent reconstruction requested. It is a sufficiently separated
recursion theorem, not a theorem for every geometric cascade.

Exact inherited sources read completely for this extension:

* TSR, `../2026-10-28-window/counterexample_probe_temporal_shell_entropy_response.md`,
  `8a3b85abace47cb09e57420bfe4725c7c62e374e`.
* LAR, `../2026-10-28-window/counterexample_probe_lacunary_actual_response_recursion.md`,
  `99ad31d83f15277288aac5291f0271171cd9bf5d`.
* EAD, `../2026-10-28-window/entropy_approximation_square_dini.md`,
  `c768eb6483a15983af4500de266b21f73296f129`, EAD1 and EAD5:
  the actual finite-shell phase entropy bound from an initial positive
  moment. This note imports that theorem and does not independently
  re-audit its upstream copy-score and entropy-rectangle results.

The two new payments are the low EUCLIDEAN spatial frequencies, absent
on the torus, and the real spatial tails when converting L2 to L1.
No projection modulo a torus, and no discarded spatial lift cell,
appears in the conclusion.

## ELR1. Statement

Work in real (x,v) in R^2, d=1, with X'=V and stable order
0<sigma<2. Fix lambda,Lambda, a0 in [lambda,Lambda], a horizon T,
and an initial probability mu0 with finite beta moment for some
0<beta<min(1,sigma). Consider actual finite-proposal laws with

    k_N(t,z,w)=a0+sum_(j<=N) B_j(t,z,w)1_(E_j)(w),
    E_j={1/M_j<|w|<2/M_j}, M_(j+1)>2M_j,
    |B_j|<=B_*, lambda<=k_N<=Lambda,

where each B_j is Borel and increment-even. For every prescribed
positive summable sequence epsilon_N, one may choose M_N sufficiently
large after the old blocks are known, uniformly BEFORE the choice of
the new admissible B_N, so that

    ||rho_(N,x)-rho_(N-1,x)||_(L1([0,T]xR))<=epsilon_N.  (ELR1.1)

Here rho_(N,x) is the physical-time-retaining REAL spatial occupation
density. The free N=0 occupation has a density for almost every t>0,
even when mu0 is atomic, because its independent integrated stable
noise has a spatial density.

Every weak path limit therefore has spatial occupation density rho_x
with

    ||rho_x-rho_(0,x)||_L1<=sum_N epsilon_N.             (ELR1.2)

The construction can pay any finite list of separate old-head moduli
at the same scale. In particular it applies simultaneously to two
initial populations and two different choices of the new block.
Their eventual coefficients need not be the same for this statement.

## ELR2. The Euclidean finite-horizon free response

Let G_s be the real stable spatial density of the additive kinetic
reference, with Fourier transform

    Ghat_s(xi)=exp[-a |xi|^sigma s^(1+sigma)/(1+sigma)].

For a signed source H extended by zero in time, use the truncated
causal response

    R_w^T H(t,y)=int_0^T int
           D_(s w)G_s(y-x-sv) H(t-s,x,v) dx dv ds,
    D_z f=(f(.+z)+f(.-z)-2f)/2.

On output times [0,T] this is the complete causal response for a
source supported in [0,T]. TSR2's stable-density derivative and
translation argument is on Euclidean space before periodization,
so it directly gives

    ||R_w^T H||_L1(dt dy)<=C |w|^sigma ||H||_L1(dt dx dv). (ELR2.1)

Take the temporal and Euclidean spatial Fourier transform. Choose
the probability weight pi(v)=c(1+v^2)^(-(1+beta0)/2), with any fixed
0<beta0<sigma; it is bounded and has bounded one-dimensional marginal.
For |xi|>=1, TSR3's ray Cauchy--Schwarz proof applies verbatim.
Truncating its positive lag integral at T only reduces its scalar
L2 kernel norm. Thus, for 1/M<|w|<2/M, it gives

    ||R_w^T||_(weighted L2 -> L2; |xi|>=1)
                                <=C M^(-sigma)e_sigma(M),

where e_sigma(M)=M^(-1/2) if sigma<=3/2 and M^(sigma-2)
if sigma>=3/2, and the input norm uses dx dv/pi(v).

For the missing frequencies |xi|<=1, use instead

    |cos(s xi w)-1|<=C |xi|^2 s^2 |w|^2,
    |Hhat(omega,xi,s xi)|
                   <=||Hhat(omega,xi,.)||_(L2(dv/pi)),

the second inequality following from integral pi=1. Integrating
0<s<T gives the multiplier bound C_T |xi|^2 |w|^2, in particular
C_T |w|^2. Plancherel therefore yields

    ||R_w^T H||_L2(dt dy)
        <=C_T M^(-sigma)e_sigma(M)
                                      ||H||_(L2(dt dx dv/pi)). (ELR2.2)

Indeed M^(sigma-2)<=e_sigma(M) for all the indicated sigma.
This finite-horizon estimate avoids the spurious low-frequency
divergence one would get by optimizing an infinite-lag ray at xi=0.
The actual zero mode itself has response zero.

## ELR3. Entropy supplies the actual source and compact-target L1 bound

EAD applies to each actual finite head with factor a0 and remainder
the finite shell sum. Its weighted square remainder budget is at
most C T N B_*^2. Stable upper bounds and the fixed initial moment
also give a uniform positive moment of sup(|X|+|V|). Hence

    int_0^T int rho_N log_+ rho_N <= C_T(1+N),
    E'_N:=int_0^T int rho_N log_+(rho_N/pi(v))
                                             <=C_T(1+N). (ELR3.1)

The second assertion uses log(1/pi(v))<=C_beta(1+|v|^beta).
It does not require the infinite reference measure dx pi(v)dv to
be a probability: only the explicitly displayed positive entropy
integral is used in the following truncation.

For the new block source B_N rho_N, split rho_N/pi at L>1. The low
part has weighted L2 norm at most B_* sqrt(LT); the high part has
L1 norm at most B_* E'_N/log L. Integrate ELR2.1--2.2 over E_N.
Its Levy mass is C M_N^sigma, while
integral_E_N |w|^sigma nu(dw)=C log 2. On the compact target
[0,T]x[-R,R], Cauchy--Schwarz now gives

    ||R_(E_N)^T(B_N rho_N)||_L1(target)
       <=C_(T,R) B_*[e_sigma(M_N)sqrt(L)+E'_N/log L].

Choose L=e_sigma(M_N)^(-1), at sufficiently large M_N. Then

    ||R_(E_N)^T(B_N rho_N)||_L1(target)
       <=C_(T,R)[sqrt(e_sigma(M_N))+(1+N)/log M_N].      (ELR3.2)

Everything is uniform in the bounded Borel new coefficient, including
its temporal, spatial, velocity, and increment complexity.

## ELR4. Old-law convergence and the old response term

At a FIXED head length, EAD also bounds occupation entropy relative
to the finite probability reference

    dt zeta(x)pi(v) dx dv,
    zeta(x)=c(1+x^2)^(-(1+beta0)/2).

The additional negative logarithm is paid by the spatial moment.
Thus LAR2's bounded-Borel approximation argument works on real phase
space with this finite reference. Stable tightness, no deterministic
velocity jumps, and

    ||(A_new-A_old)phi||_infinity
                    <=C B_* ||D_v^2 phi||_infinity M^(sigma-2)

show that every new-shell path limit solves the OLD Borel problem.
Its finite-proposal construction is unique by the same bounded
perturbation Volterra argument as LAR2. Consequently convergence to
the old law is uniform over all choices of the new bounded block.

For each fixed old shell, LAR3's response compactness is also valid
on the compact Euclidean target [0,T]x[-R,R]. The details have no
torus dependence: first discard lags below delta using the fixed
finite shell intensity, and discard source phase tails using their
uniform moment and ELR2.1. Approximate the fixed old Borel coefficient
in the product finite reference by bounded continuous functions;
the fixed-head entropy bound pays the approximation error. For the
remaining compact source and positive lags, the real free kernel and
its translates are continuous bounded functions. A finite target net
turns weak source convergence into uniform target convergence.

It follows that the OLD response part in the exact identity

    rho_(N,x)-rho_(N-1,x)
       =sum_(j<N)R_(E_j)^T[B_j(rho_N-rho_(N-1))]
                       +R_(E_N)^T[B_N rho_N]             (ELR4.1)

tends to zero in L1 of every such compact target, uniformly over
the new block. The initial free contribution cancels for ANY fixed
common initial law; it need not be spatially uniform or have a
phase density. This is the same old-source term that cannot be
omitted in a nonlinear actual-law recursion.

## ELR5. Real tails close the full L1 recursion

For a uniform C_T independent of all shell locations and head sizes,

    int_0^T P(|X_t|>R)dt<=C_T R^(-beta).

At step N first choose a finite R_N so the sum of the two ACTUAL
spatial tails outside [-R_N,R_N] is at most epsilon_N/3. Next choose
M_N so large that the old response on the compact target is at most
epsilon_N/3 and ELR3.2 is at most epsilon_N/3. All choices precede
the new block and are uniform over it. Equation ELR4.1 then proves
the whole-space estimate ELR1.1.

Only the actual positive spatial laws were used to pay the target
tails. No unproved weighted tail estimate for a signed response was
inserted. Summation proves ELR1.2 and spatial absolute continuity of
every weak path limit, exactly as in LAR5.

For cosine blocks with finitely many deterministic clock resets in
each finite head, the infinite actual generator is identified too.
Finite-head smooth-test generators are continuous in phase and in
time away from finitely many deterministic cuts. Those cuts have
zero time measure. Their tails converge uniformly on smooth tests
because sum M_j^(sigma-2)<infinity. The ODF/CFU passage therefore
constructs the specified infinite raw law, and CFU makes it unique.
This is a separate payment from the spatial L1 conclusion.

## ELR6. Application scope

Two different anchors with the same compact receiving velocity law
have strictly positive free spatial densities at every t>0, because
the integrated additive stable increment has a strictly positive
density. On any fixed positive-length time interval J away from
zero their free spatial occupations therefore have overlap

    c_J=int_J int min(rho_(0,x)^0,rho_(0,x)^1) dx dt>0.

Choose the two ELR error budgets with sums less than c_J/4. Their
actual infinite spatial occupations retain positive REAL overlap.
The same scale is chosen after paying both old-head moduli. This
applies to the opposite cosine cascades of PTD with arbitrarily large
minimum shell gaps; the phases are fixed only after each scale is
chosen, as permitted by the uniform new-block statement.

The theorem does not apply automatically to a fixed geometric Q.
Its old-head modulus and its (1+N)/log M_N payment remain explicit
extra choices. The later common-kernel phase-carrier gluing changes
no occupation of either actual branch, so it preserves this overlap,
but it does not turn it into an unrestricted kernel theorem.
