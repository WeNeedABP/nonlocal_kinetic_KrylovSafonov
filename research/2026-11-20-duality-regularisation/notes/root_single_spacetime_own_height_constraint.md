# One space-time source constraint and one global dual multiplier

Date: 20 November 2026. Author: `/root`.
Identifier: **GST34**.
Status: finite-stage constrained dual, positive fixed-point construction,
and the integrated native own-height/fine-face implication. The favorable
tail bound is not proved. This construction changes the actual auxiliary
law and re-establishes only the resources explicitly listed below.

Complete inputs: ODP32 **9edd85a43b8cd33bbb186cfeefc1c6de509875ac**
and its audit **4d77393a6e47ee354cca60ccb995266238744f68**;
PTS34 **1f42952965916a45d0d37cd245a8e80580bb04c9**, audited here
at **c4b742daf22558347f6cf4b504325a842cd564de**; QFF34,
SWQ34 **3cdaf5671739f34a4c31858ff7b01737618599a9**, and its
audit **b36e8e69f47b40d6bb3a57fdad03a188dc01ef57**. GOT34
**083ad87e3b54e5e919023d5fbe7c5ce364a01a7a** independently
supplies the related causal per-time aggregate constraint. The new
point is that the passive wedge needs only an occupation-height
bound, permitting ONE constraint over the whole space-time interval.

## 1. Fixed finite experiment and the required source resource

Fix T<=1/4, a native alpha, one classical stage W_j, its original
comparison row k_* in [lambda,Lambda], and a bounded phase box D_j
on which its original source equation is valid. Kill at the literal
first exit tau_j, recording its true receiving phase and time.
All source controls below act only before that actual exit. Let

    ell=lambda/2, U=Lambda+lambda/2,
    A={rho<|w|<R_mark},
    l=ell-k_*, r=U-k_*,
    a(t,z,w)=delta_(0,w)^2 W_j(t,z).                (G1)

As in ODP, l<=-lambda/2<0<lambda/2<=r. The row is k_*+u on A
and the full constant ell baseline outside A. Keep any declared
smooth state cutoff outside the live box; it does not affect the
stopped law. All parameters are finite before any j passage.

Let M_i(t) be a candidate LIVE pair supported in D_j, with
nonnegative densities for almost every t>0 and masses at most p_i.
Write M=M_0+M_1 and

    s_M(t,z)=d(M_0-M_1)/dM in [-1,1].              (G2)

Its value on zero total density is immaterial. Use the same fixed
positive observer ages, output cutoff, positive padding and bounded
quadratic tests as PTS. Let c_M(t,z,w) denote the exact backprojected
passive-tail coefficient for the declared objective. For the wedge,
its age integral at time t is over e<h<H-zeta t and is zero when
that interval is empty. The objective is declared BEFORE the law
is constructed. Its scalar comparison gain is

    J_M(u)=(1/2)int_0^T int M_t(dz)int_A c_M u nu(dw)dt.
                                                               (G3)

The source constraint will be

    A_M(u)=(1/2)int_0^T (T-t)int M_t(dz)
                             int_A s_M a u nu(dw)dt <=0.      (G4)

It preserves only the weighted MEAN own-field drift. In particular
it does not say that either deterministic height is a subsolution
under the new row at every state, or that W_j is a martingale.

## 2. The exact dual has one nonnegative number

Put b_M(t,z,w)=(T-t)s_M(t,z)a(t,z,w). At a fixed candidate flow,

    D_M(c,b)=sup {J_M(u): l<=u<=r, A_M(u)<=0}

has the exact dual

    D_M(c,b)=inf_(tau>=0) (1/2)int_0^T int M_t(dz)int_A
          [r(c_M-tau b_M)_+ +(-l)(c_M-tau b_M)_-]nu(dw)dt.
                                                               (G5)

There is ONE scalar tau, independent of t,z,w. If b_M is zero
almost everywhere, the constraint is void. Otherwise the scalar
dual is coercive because both interval margins are at least
lambda/2. At a positive minimizing tau its one-sided derivatives
permit a tie-set interpolation with A_M(u)=0. At tau=0, the
one-sided optimality condition permits A_M(u)<=0. This proves
strong duality directly, including atomic measure components.
The zero control is feasible and a strict feasible control exists
when b_M is nonzero, by taking a small negative multiple of its
sign. No old pointwise constraint has been silently retained.

For later uses a nonnegative allowance d_alpha may be kept:
A_M(u)<=d_alpha changes the dual to

    inf_(tau>=0) [tau d_alpha + the integral in G5]. (G6)

The allowance has a real height-occupation price d_alpha/alpha.
It cannot be called negligible without comparing that price to
the fine-core parameter m below.

## 3. A finite penalty makes the global selector continuous

For eta,beta>0 maximize, over the interval constraints alone,

    J_M(u) -(eta/2)int_0^T int M_t int_A r0(w)u^2 nu dt
                         -(beta/2)[A_M(u)]_+^2,
    r0(w)=min(|w|^2,1).                            (G7)

The unique weighted-Hilbert maximizer, up to zero source mass, is

    u_M^tau=clip_[l,r][(c_M-tau b_M)/(2eta r0)],
    tau=beta[A_M(u_M^tau)]_+ >=0.                 (G8)

For fixed M, the function A_M(u_M^tau) is continuous and
nonincreasing in tau. Thus the scalar equation in G8 has a unique
nonnegative solution; its left side is strictly increasing after
moving the right side to the left. Borel dependence follows from
the infimum of rational crossing thresholds. No source-density
lower bound is needed.

At these finite parameters |A_M|<=C_j, so tau<=beta C_j. The
elementary PTS posterior inequality, integrated in time, gives

    int_0^T int N_t |s_M-s_N|
                    <=C sum_i||M_i-N_i||_(L1(dt dz)).        (G9)

The output tests have the same fixed-parameter Lipschitz bound as
PTS. For fixed tau in [0,beta C_j], clipping therefore gives the
integrated rate estimate with constant C_j(1+tau). Monotonicity
of the scalar root also gives

    |tau_M-tau_N|
       <=beta |A_M(u_M^(tau_N))-A_N(u_N^(tau_N))|
       <=C_(j,eta,beta) sum_i||M_i-N_i||_(L1(dt dz)).          (G10)

To check the first inequality, compare the two increasing root
functions at tau_N; their slopes in the monotonicity sense are
at least one. The change in A has a linear density-measure part
and a row part controlled by G9. Consequently the nonlinear
accepted proposal RATE MEASURES are globally Lipschitz in the
space-time L1 norm on the declared bounded-mass class. The row
need not be pointwise Lipschitz in the raw posterior.

The actual linear gain and source violation satisfy

    J_M(u_(eta,beta))>=D_M(c,b)-C eta T int r0 nu,
    [A_M(u_(eta,beta))]_+<=sqrt(2 C_J/beta).         (G11)

The first estimate compares G7 with a constrained maximizer,
whose penalty is zero. The second compares with u=0 and uses
the uniform bound J_M(u)<=C_J at the fixed positive ages. The
constant C_J may depend on the actual finite age objective; it
has not been replaced by a structural constant. For each fixed
alpha and age tuple, beta_j can make the latter bound at most
alpha epsilon_j, with epsilon_j tending to zero.

## 4. A positive compact mild map supplies an actual law

The selector in G8 depends on the complete candidate time flow,
so the causal short-interval contraction used in PTS is not the
right existence argument. The following finite-stage compact
positive map avoids any such causal assertion.

Let P^D_(t,s) be the killed constant-ell kinetic stable baseline.
Let N_D(M) be the accepted annular gain inside D_j minus the
full outgoing accepted rate, including proposals that truly exit.
Put L0=Lambda nu(A). Then

    B_i(M)=N_(D,i)(M)+L0 M_i >=0,
    int B_i(M(t))<=L0 int M_i(t),                 (G12)

and define

    Phi_i(M)(t)=exp(-L0 t)P^D_(t,0)M_i(0)
       +int_0^t exp[-L0(t-s)]P^D_(t,s)B_i(M(s))ds. (G13)

On the closed convex set of nonnegative L1 space-time density
pairs supported in D_j with time-slice masses at most p_i,
Phi preserves nonnegativity and these mass bounds. It is
continuous in L1(dt dz) by G9--10 and contraction of the positive
baseline. No TV continuity of the initial atoms at t=0 is needed.

Here is an explicit compactness argument for this map. For an
input in that set, B_i is a positive immigration measure supported
in the fixed bounded phase box, with total space-time mass at
most L0 p_i T. Its killed baseline evolution can be written as
the FREE constant-ell evolution of this immigration and the
initial measure, minus the free evolution of its literal baseline
exit measure. The exit measure has total mass at most
p_i+L0 p_i T. These exit measures are uniformly tight: x exits
are on the bounded spatial boundary; a velocity overshoot beyond
V requires a baseline mark of size at least V-C_(D_j), whose
compensator is bounded by C V^(-sigma) times the uniformly
bounded live mass-time. This also covers continuous exits at the
velocity boundary. Only finite-stage constants are used.

For ANY family of uniformly tight space-time measures with bounded
total variation, free constant-baseline evolution is compact into
L1(dt dz) after restricting its elapsed age to t-s>=epsilon>0.
Indeed on compact source time/phase sets the positive-age kinetic
stable density is continuous as an L1(dt dz) kernel in the source
parameters. Its compact parameter family has finite L1 nets, and
integrating against bounded measures preserves total boundedness.
The recent elapsed-age part has L1 space-time norm at most
epsilon times the total input variation, by Fubini and mass
contraction. Tightness removes the source tails. Letting epsilon
decrease proves compactness of the full causal convolution.

Applying this to the positive immigration and its bounded exit
measure proves relative L1 compactness of Phi's range. The fixed
initial term causes no problem. Thus the continuous compact map
in G13 has a fixed point by Schauder's theorem. All outputs have
ordinary densities for almost every positive time, since the
killed transition measure is dominated by the free baseline
density. Null-set choices for the raw posterior are immaterial.

Freeze that deterministic fixed point and its global number tau.
The selected row is now a bounded Borel function of current time,
state and mark. Finite-rate interlacing with the baseline, with
the literal stop, produces an actual common Markov law. Its
linear killed mild equation is G13 with that row; uniqueness
identifies its two entrance cohorts with the fixed point. The
law is not conditioned on future random outcomes. The global
fixed point determined a deterministic coefficient before this
path construction, and the actual immutable label never enters
the pathwise acceptance rule.

## 5. Re-establish exactly the occupation-height budget

Let F_i=alpha H_i be the globally nonnegative original native
own fields with zero limiting own birth. The deterministic
barrier estimates hold for every row in [ell,U]. On live sources,
their actual generator therefore obeys

    (T+L_q)F_i
       <=A alpha+epsilon_j^0
                  +(1-2i)(1/2)int_A a u nu,       (G14)

where the classical and excluded-annulus errors epsilon_j^0
can be made o_j(alpha) at fixed alpha. The complete true inner
and outer receivers remain in those error estimates, as in ODP.
Average G14 against the actual LIVE labelled law. The last term
is exactly the integrand defining A_M, not an assumed estimate
on a different law.

For X(t)=E F_I(t wedge tau_j,Z_(t wedge tau_j)), stopped Dynkin
and time Fubini give

    int_0^T X(t)dt
       =T X(0)+int_0^T (T-t)
                  E[1_(t<tau_j)(T+L_q)F_I(t,Z_t)]dt
       <=T X(0)+A alpha T^2/2+epsilon_j^0 T^2/2
                                                   +A_M(u). (G15)

Use G11 and the genuine initial own birth. After the j-first
passage at every fixed native tuple,

    limsup_j int_0^T E[1_(t<tau_j)H_I(t,Z_t)]dt
                                                <=A T^2/2. (G16)

Nonnegativity of the literal exit height justifies replacing the
stopped X(t) by its live part in this bound. No arbitrary further
stopping-time or pointwise-in-time height bound is asserted.
With the allowance in G6, the right side gains d_alpha/alpha.

## 6. The actual passive fine face needs only G16

At each t the deterministic GAP/QFF good-core construction is
unchanged. For alpha m small, h_fine=exp(-B m), B>8sigma+2,
its bad-mass estimate can be integrated directly in physical time:

    int_0^T M_(h_fine)(M_0(t),M_1(t))dt
       <=(C/m) int_0^T E[1_live H_I]dt
                                      +C T exp(-c_B m).    (G17)

The core separation uses only the original deterministic fields;
their source estimate enters exclusively through G16. Hence
the QFF age weight with delta=c_w log(m)/m, c_w B<1, still gives
Fine->0. The slower SFT choice m=sqrt(log log(1/alpha)) is one
legal choice, but is not required for this passive conclusion.
If d_alpha is allowed, the precise additional condition is

    w(h_fine) d_alpha/(alpha m) ->0.               (G18)

For the LIVE forward equation the true exit is a negative measure
source. Its tested quadratic loss, integrated over any of the
declared age regions, is at most

    [int_e^H w(h)dh] P(tau_j<=T)
                               <=H/(1-delta) P(tau_j<=T). (G19)

The upper-row exit estimate sends this to zero in the same first
j limit. It is retained in the finite-stage identity. Applying
SWQ and its inner absorption, including the strengthened IFA
version if desired, therefore yields on THIS actual law

    liminf_(alpha->0) liminf_j
         [-int_(Omega_e)w Tail^j dhdt]>=c_init>0.   (G20)

Initial overlap and the declared upper sloping face have exactly
the same roles as in SWQ. No later-time compact-mass lower bound
or normalized-height pointwise source inequality has been used.

## 7. Exact research frontier after the global reduction

The same actual law has G11's optimized tail comparison and the
necessary negative-tail inequality G20. Its exact remaining dual
test is G5, with ONE nonnegative global scalar and the genuine
time weight (T-t)s_M a. This is a strictly weaker feasible-source
restriction than ODP's pointwise equality or GOT's per-time mean
restriction. It gives a new concrete sign problem, not a proof
that its optimum is nonnegative.

The construction does NOT inherit ODP's W square-work, either
individual deterministic height source, full inverse-power birth
budget, or conditional stopping estimates. Those would require
additional verified mean constraints or a new argument. Likewise
optimizing this declared wedge does not optimize another age
objective for free. The root/native source and objective remain
matched at every finite parameter tuple, and no complete target
resolution is claimed here.
