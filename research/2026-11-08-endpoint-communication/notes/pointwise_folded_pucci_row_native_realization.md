# A continuous pointwise folded Pucci row preserves the native ledger

Date: 2026-11-09 UTC. Authors: `/root` (row construction and coercive
comparison) and `/root/cohort_decoder` (reconstruction and realization).
Abbreviation: FPR.
Status: **proved auxiliary pointwise-row realization and fixed-profile
common-family candidate; independent audit requested.** No uniform
Feller or spatial-overlap estimate is asserted.

FCT pays the full native curvature and raw drift by controlling the
common folded field, but its limiting row may retain hidden history.
Here a continuous regularization of the folded Pucci-minimizing row
can be fixed pointwise BEFORE the actual law is constructed. The
small deterministic smoothing debit is summable on the ancient horizon.

Frozen inputs: MRP `24bf43568433987c8b6f000bae1ca60d227d8b25`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`;
FCT `b3f34dfd7a48b0688607428c506c076c3ae43a50`;
FHC `61ab2f0e0d4518f56a95b69403bbf3992af91323`;
FHS `14bef5e94e3b23037833b936e145fc4dfdbb01c8` and its independent
audit `58f9de8bf760c98a71f27cb92355514c9c5bdf1d`.

## 1. Fix one continuous, increment-even row

Let U=U_alpha be the same original continuous ancient raw profile,
in the convention X'=V. Its original MRP actual martingale laws
have even rows lambda<=k<=Lambda. Define

    H(t,z)=d(U(t,z)),       d(u)=min(u,1-u),
    r(w)=min(|w|^2,1),
    psi(a)=a/sqrt(1+a^2).

Choose any continuous strictly positive epsilon(t). The proposed
pointwise multiplier, for w!=0, is

    q_epsilon(t,z,w)
       =(Lambda+lambda)/2
          -(Lambda/2)psi(delta_w^2 H(t,z)/[epsilon(t)r(w)]).
                                                               (FPR1)

It is increment-even and satisfies, at EVERY point and mark,

    lambda/2<=q_epsilon<=Lambda+lambda/2.                (FPR2)

For each fixed nonzero w it is continuous in (t,z). No derivative
of U or H is used. The value at w=0 is immaterial. In particular
q_epsilon contains neither an immutable tag nor the original
history-dependent row k.

Set

    M_sigma=int r(w)nu(dw)<infinity,
    eta(t)=(Lambda/4)M_sigma epsilon(t),
    e(t)=int_0^t eta(s)ds.                              (FPR3)

For the stated psi, |a|-a psi(a)<=1. For every k in [lambda,Lambda]
and every real D, consequently,

    [q_epsilon(D)-k]D
         <=-(lambda/2)|D|+(Lambda/2)epsilon(t)r(w).
                                                               (FPR4)

Indeed the midpoint coefficient satisfies
|(Lambda+lambda)/2-k|<=(Lambda-lambda)/2. The remainder in FPR4
is the only smoothing error and has an integrable mark weight.

## 2. Original concavity pays the additional raw curvature

Fix an original MRP birth law on a finite strip, so U_t=U(t,Z_t)
is a true martingale. Put s(u)=+1 for u<=1/2 and -1 above. Its
concave Tanaka decomposition is

    H_t=H_0+N_t^H-C_t^k,              C^k increasing.    (FPR5)

The possible continuous martingale part is included. Write

    R_d(u,v)=d(u)+s(u)(v-u)-d(v)>=0,
    R_pair(t,z,w)=R_d(U(t,z),U(t,z+w))
                          +R_d(U(t,z),U(t,z-w)).

Then the pointwise identity is

    delta_w^2 H=s(U)delta_w^2 U-R_pair,
    |delta_w^2 U|<=|delta_w^2 H|+R_pair.                (FPR6)

The jump component of C^k is the actual predictable concavity
compensator. Even pairing and the original row lower bound give

    dC_t^k >=(lambda/2)int R_pair(t,Z_t,w)nu(dw)dt.     (FPR7)

Its continuous local-time component is additional and nonnegative.
It must not be omitted when U itself has a continuous martingale part.

## 3. Finite-annulus change of law and two closed constraints

Let E_n={1/n<=|w|<=n}. On that annulus replace the original row
by q_epsilon, keeping the original row elsewhere. This is a genuine
finite-annulus jump likelihood: its intensity ratio is bounded and
strictly positive, and its squared clock is finite on each finite
horizon. The changed law preserves the full initial law, actual
receiving states, evenness, kinetic transport and zero symmetric
velocity drift. Its likelihood constants can grow with n and are
not used to transfer native expectations.

Under the changed law the exact raw drift is

    U_t=U_0+N_t^n+B_t^n,
    dB_t^n=(1/2)int_(E_n)(q_epsilon-k)delta_w^2 U nu(dw)dt.
                                                               (FPR8)

Likewise the original concavity clock in FPR5 gives

    H_t-e(t)=H_0-e(0)+N_t^{H,n}-K_t^n,
    dK_t^n=dC_t^k
       -(1/2)int_(E_n)(q_epsilon-k)delta_w^2 H nu(dw)dt
       +eta(t)dt.                                      (FPR9)

At a later birth replace e(t) by its increment from that birth;
subtracting the same deterministic e from the profile is equivalent.
The original path clock C^k is retained on this equivalent finite
prefix law. No claim identifies it with the changed law's concavity
compensator.

Equations FPR4, FPR6 and FPR7 imply the MEASURE inequalities

    dK^n >=dC^k+(lambda/4)int_(E_n)|delta_w^2 H|nu(dw)dt,
    dK^n >=(lambda/4)int_(E_n)|delta_w^2 U|nu(dw)dt.
                                                               (FPR10)

Thus K^n is increasing. Since |q_epsilon-k|<=Lambda,

    |dB^n| <=C_0 dK^n,              C_0=2Lambda/lambda.
                                                               (FPR11)

The following are therefore class-D supermartingales:

    H-e+U/C_0,             H-e-U/C_0,
    H-e+(lambda/4)int_0^. int_(E_m)|delta_w^2 U|nu(dw)dt,
                                        for every m<=n. (FPR12)

These are closed continuous phase constraints with additive clocks.
They avoid taking a limit of the discontinuous cusp sign or of the
old concavity compensators themselves.

## 4. Direct native estimates independent of the annulus

Under every changed law the row has the fixed upper bound FPR2.
AHB therefore gives directly

    ||sup_(t<=T)dist(U_t,[0,1])||_2<=C D_alpha(T).

Write O_* for this overshoot and E_T=int_0^T eta(t)dt. The original
near-bit initial law satisfies d(U_0)<=|U_0-I| in expectation.
Optional sampling in FPR9 gives

    E K_T^n <= C D_alpha(T)+E_T.                         (FPR13)

At bounded localizations, integration by parts in K^n(H-e), using
H-e<=1/2 and H-e>=-O_*-E_T, gives

    E(K_T^n)^2/2
       <=(1/2)E K_T^n+E[K_T^n(O_*+E_T)].               (FPR14)

Consequently, with D_tilde=C D_alpha(T)+E_T,

    E(K_T^n)^2 <= C(D_tilde+D_tilde^2),
    E TV(B^n)+E int_0^T int_(E_n)|delta_w^2 U|nu
                                                   <=C D_tilde.
                                                               (FPR15)

The constants are independent of n and of any likelihood bound.
From a general deterministic birth these estimates are finite and
locally uniform in the birth point; the first expectation need not
be small because d(U) need not initially be near zero. This is
sufficient for all-birth compactness.

## 5. The limit has the exact pointwise row

Use the stable maximal moment and cadlag compactness on a fixed
finite strip. For a smooth compactly supported phase test phi,
the finite-annulus generator differs from the fixed q_epsilon
generator by at most

    C_phi[n^(-(2-sigma))+n^(-sigma)],                   (FPR16)

uniformly in the departure phase and the old hidden row. Taylor's
bound controls |w|<1/n and boundedness controls |w|>n.

Moreover the fixed generator

    A_epsilon phi(t,x,v)=v.grad_x phi(x,v)
       +(1/2)int delta_w^2 phi(x,v)q_epsilon(t,x,v,w)nu(dw)

is continuous in (t,x,v). For each nonzero w the integrand is
continuous, and the uniform r(w)nu(dw) domination permits dominated
convergence. It is bounded for compact smooth phi. Consequently
the martingale identities pass to the limit with EXACT generator
A_epsilon, not merely with a relaxed barycenter lying in FPR2.
Its actual jump compensator is the explicit universal Borel row
q_epsilon(t,Z_(t-),w)nu(dw)dt, with the usual zero drift and zero
continuous velocity covariance.

The fixed-annulus continuous-field passage in FCT passes every
constraint FPR12. Let their limiting two canonical clocks define

    H-e=H_0-e(0)+M^H-K,
    U=U_0+M+B.

Exactly as in FCT, taking their sum and difference gives

    |dB|<=C_0 dK,
    dK >=(lambda/4)int |delta_w^2 U|nu(dw)dt.           (FPR17)

No limit of the old row or old C^k is needed for this conclusion.
The clocks are continuous because the actual phase has no predictable
jumps and the field is continuous.

## 6. Common all-birth continuation and its own native fidelity

For one fixed finite T, apply the FHC/FHS construction to fibers
with the FIXED generator A_epsilon and the countable constraints
FPR12. Nonemptiness from every birth was established above. The
continuous generator, locally uniform stable moments and fixed-
annulus clocks give a closed locally compact birth graph. The
constraints are stable under stopping-time conditioning and pasting:
the deterministic e and the curvature clocks have the same additive
increment rule. Thus the discounted selection yields one normal
strong Markov Hunt phase family from every birth, all with the
SAME explicit pointwise q_epsilon row.

This is a new selected family, not an assertion that every solution
of that martingale problem is unique or Markov. When the prescribed
joint initial (Z_0,I) is mixed through it, the same phase continuation
is used at a given initial state for either tag. The initial tagged
law is unchanged. Its OWN FPR13--17 estimates and the deterministic
range envelope then give, for F=clip_[0,1]U,

    sup_(t<=T)E|F_t-I|+E TV(B^F;[0,T])+E[M^F]_T
                                     <=C[D_alpha(T)+E_T],
    E int_0^T int |delta_w^2 U|nu(dw)dt
                                     <=C[D_alpha(T)+E_T]. (FPR18)

Raw square-integrability follows from FPR14 and |dB|<=C_0dK;
clipping, its continuous/BV source, and the full bracket are handled
as in FCT. Conditional true POST estimates follow from the same
supermartingale inequalities, with the additional deterministic
future debit int eta. A genuine common finite source can be marked
on this fixed-row family with all true exits and receiving states
retained.

For clarity, concave Tanaka on the limiting law gives

    dC^d=dK-eta(t)dt+s(U_-)dB,
    0<=dC^d<=(1+C_0)dK.                                (FPR19)

Thus actual buffered branch changes remain paid. The continuous
local-time term is still included, not removed by fixing the row.

## 7. A finite ancient-horizon debit and the remaining quantitative task

Take, for example,

    epsilon(t)=alpha^2/(1+t)^2.

Then E_T<=C alpha^2 for EVERY T. Each finite-strip construction
therefore has the explicit native error
C[D_alpha(T)+alpha^2], rather than alpha^2 T. If a single global
actual law is desired, the same locally uniform estimates, fixed
generator and closed constraints permit AHB's diagonal compactness
over successive horizons. This yields one global actual law with
that same explicit row and all finite-horizon budgets. It does not
assert that separately selected finite-T Hunt families agree; the
common Hunt-family statement above is on one fixed finite strip.

Although q_epsilon is continuous for fixed alpha and nonzero mark,
its modulus can deteriorate as alpha, epsilon or the mark size
decrease. No uniform Feller bound or transition-density estimate
follows from the construction. The original native spatial overlap,
conditional physical-time trace and signed collision-current
obligations remain unproved.

The completed gain is an explicit tag-independent, history-independent
continuous pointwise row, one actual common phase family on each
fixed strip, and the full raw-curvature/BV/native-field ledger with
a summable deterministic error. It strengthens FHC's selected phase
family without importing any unproved quantitative communication.
