# A causal additive reference selected by paired curvature

Date: 3 November 2026. Author: `/root`. Status: written auxiliary candidate; independent reconstruction requested. Abbreviation: PCR.

This develops the signed PGC defect directly. It constructs the required additive reference rather than assuming a fixed point for it. The new residual measures cancellation of paired curvature across reference states. A bound for that residual from the original profile energy is still missing; no unrestricted Hölder conclusion follows.

## PCR1. Scope and conventions

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, a finite horizon T, and nu(dw)=|w|^(-d-sigma)dw. Let k(t,x,v,w) be one Borel state row, even in w, with lambda<=k<=Lambda. Its generator is

    L_k F(z)=1/2 integral delta_w^2 F(z) k(t,z,w) nu(dw),
    delta_w^2 F(x,v)=F(x,v+w)+F(x,v-w)-2F(x,v).

Let U be a bounded classical backward profile on [0,T] times the whole phase space, with 0<=U<=1,

    (partial_t+v.grad_x+L_k)U=0.                    (PCR1)

Assume its full phase derivatives through order two are uniformly bounded, and its displayed time and transport test derivatives are continuous locally in the full variables. The equation then bounds the material derivative uniformly through the velocity increment estimate. The full phase derivative premise also gives bounded derivatives of the additive backward continuation of U(T,.). All arguments below also work after the usual bounded-test localization if the displayed Dynkin identities and uniform increment envelopes are supplied. The whole-space, uniform-derivative formulation is the exact scope proved here, not a claim that a local target profile automatically has such an extension.

Let eta_0,eta_1 be two probability initial laws with compact phase support. Actual laws P_i with row k are assumed given, and use the same initial laws. Their profile values are martingales. An additive reference has one deterministic measurable multiplier a(t,w), even and in [lambda,Lambda], shared by both initial laws. Denote its phase laws by q_i(t). It has no state feedback once constructed.

## PCR2. Existence of a reference maximizing paired additive curvature

There exists such an additive a for which, for dt nu(dw)-almost every (t,w),

    A(t,w)=integral delta_w^2 U(t,z) [q_1(t)-q_0(t)](dz),

    a(t,w)=Lambda when A(t,w)>0,
    a(t,w)=lambda when A(t,w)<0.                   (PCR2)

At A=0 any value in the interval is allowed. This is a causal reference selection: a on a time interval can be approximated using only the reference laws at the preceding time-grid point and the supplied deterministic profile.

### Construction and passage to the limit

On a uniform time partition, having constructed q_i^n(t_j), set the coefficient on [t_j,t_(j+1)) to Lambda or lambda according to the sign of

    A_j^n(w)=integral delta_w^2 U(t_j,z)
                                      [q_1^n(t_j)-q_0^n(t_j)](dz).

This is measurable and even in w. On that interval construct the deterministic additive symmetric jump process and integrate its velocity for position. No existence theorem for rough state-dependent rows is involved in this step.

The uniform stable upper bound gives tightness of all phase laws on bounded time intervals and equicontinuity in bounded-Lipschitz distance. One direct proof splits velocity increments at mark radius r: the probability of a mark larger than r on an interval h is at most C h r^(-sigma), and the truncated martingale has second moment at most C h r^(2-sigma). Taking r of order h^(1/sigma), and then the usual large-radius localization, gives uniform continuity in probability. Position increments are controlled by h times the path velocity supremum; uniform finite-horizon supremum tail bounds follow from the same jump split. The compact initial supports supply uniform tightness. The actual constants in this construction may depend on the fixed initial supports and horizon.

Pass to a subsequence for which q_i^n(t) converge narrowly, uniformly in t, to curves q_i(t). Also pass weak-star in the bounded coefficients on the finite measure space

    dt (1 wedge |w|^2) nu(dw).

Call the limit a(t,w). It is even and remains in [lambda,Lambda]. To identify q_i, test the additive kinetic characteristic functions. For fixed Fourier variables (xi,eta), their noise exponent is

    integral_0^t integral
       {cos[(eta+(t-r)xi).w]-1} a(r,w) nu(dw)dr.    (PCR3)

The integrand divided by (1 wedge |w|^2) is bounded and integrable against the finite control measure. Weak-star convergence gives the exponent for the limit a at each t, hence the two q_i are exactly the additive reference laws with this one shared a. Initial phases contribute their usual factor exp(i xi.x+i(eta+t xi).v). This also establishes the reference law without identifying a nonlinear state equation.

On every compact annulus in w, the delayed A_j^n converge uniformly in (t,w) to A(t,w). This uses local uniform continuity of delta_w^2 U, uniform narrow convergence and tightness of q_i^n, and the vanishing grid delay. The global envelope

    |A_j^n(w)|+|A(t,w)|<=C min(|w|^2,1)

pays both ends of the mark integral. For any bounded measurable b(t,w) in [lambda,Lambda], the discrete choice satisfies

    [a_n(t,w)-b(t,w)] A_j^n(w)>=0.

Multiply by an arbitrary nonnegative bounded test supported in a finite time/mark annulus and pass to the limit. Strong convergence of A_j^n and weak-star convergence of a_n yield (a-b)A>=0 almost everywhere. The choices b=lambda and b=Lambda prove (PCR2). There is no unexplained fixed-point assumption.

## PCR3. A sharp frozen-state upper bound for the signed defect

Write z=(x,v), let nu_t=q_1(t)-q_0(t), and form the finite signed measure

    g_(t,w)(dz)=delta_w^2 U(t,z) nu_t(dz).

Let P(t,w),N(t,w) be the total masses of its positive and negative Jordan parts. Thus A=P-N. Define

    B(t,w)=integral k(t,z,w) g_(t,w)(dz).

Only the bounds on k are used in the following algebra:

    B<=Lambda P-lambda N.

For the reference (PCR2),

    B-a A <=(Lambda-lambda) min(P,N).              (PCR4)

If A>=0, take a=Lambda and the right side is (Lambda-lambda)N. If A<0, take a=lambda and it is (Lambda-lambda)P. At A=0, P=N and the same assertion holds for any a. The bound is sharp for frozen g: choose k=Lambda on its positive part and lambda on its negative part, with the even pairing understood in the definition of g. This sharpness is an algebraic statement, not a claim that an arbitrary chosen g is realized by a target solution.

The residual can also be written

    min(P,N)=1/2 [integral |delta_w^2 U| d|nu_t|
                                    -|integral delta_w^2 U dnu_t|]. (PCR5)

It vanishes when the paired curvature has one sign. No source-receiver symmetry of k is used, and k is not moved across an integration by parts.

## PCR4. Exact comparison with the actual profile expectations

Put f=U(T,.), let u be its additive backward continuation for a, and set

    d_i=E_(P_i) integral_0^T (L_k-L_a)u(t,Z_t)dt.

All integrals are finite under PCR1's uniform test envelopes. Original Dynkin and additive Dynkin give the dual identities

    d_i=E_(eta_i) U(0,.)-E_(q_i(T)) f
       =integral_0^T integral (L_k-L_a)U(t,z) q_i(t,dz)dt. (PCR6)

Subtracting gives the exact SIGNED contrast

    D:=d_1-d_0=1/2 integral_0^T integral [B-aA] nu(dw)dt.

Consequently the new constructed reference satisfies

    D<=(Lambda-lambda)/2 integral_0^T integral min(P,N) nu(dw)dt. (PCR7)

This is a bound in reference occupation, explicitly different from the original profile bracket. It is not valid to replace either q_i by P_i without a new argument.

For any common positive component of q_0(T),q_1(T) of mass m>0, define actual errors epsilon_0=E_(P_0)f and epsilon_1=E_(P_1)(1-f). Then the elementary common-component inequality and (PCR6)--(PCR7) give

    m <= epsilon_0+epsilon_1
          +(Lambda-lambda)/2 integral integral min(P,N). (PCR8)

The existence of a structural common additive component for compact starts and a positive duration is the separate inherited QAR argument. Formula (PCR8), conditional on such a component, does not require importing that argument to establish the present identities.

## PCR5. What ordinary classical bounds pay, and why it is insufficient

Let

    e(t)=integral U(t,z)q_0(t,dz)
                  +integral [1-U(t,z)]q_1(t,dz),
    H(t)=sup_z ||D_v^2 U(t,z)||.

Because 0<=U<=1,

    P(t,w)<= integral (delta_w^2 U)_+ dq_1
                     +integral (-delta_w^2 U)_+ dq_0
            <=2e(t).

Also P<=integral |delta_w^2 U| d(q_0+q_1)<=2H(t)|w|^2. Therefore

    integral min(P,N) nu(dw)
       <=C_(d,sigma) H(t)^(sigma/2) e(t)^(1-sigma/2),          (PCR9)

with the zero-H or zero-e cases read by limits. Splitting at sqrt(e/H) proves the formula; the large-mark bound is 2e and the small-mark bound is 2H|w|^2. The derivative form of additive Dynkin gives, almost everywhere,

    e'(t)<=(Lambda-lambda) C_(d,sigma)
                           H(t)^(sigma/2) e(t)^(1-sigma/2).   (PCR10)

This is not an Osgood or Gronwall inequality at e=0: its power is strictly below one. It also contains a nonstructural derivative norm. Thus even the constructed reference does not silently solve the communication problem. The original small bracket, rather than an uncontrolled velocity Hessian, would have to pay the paired sign-cancellation residual in (PCR7), or a further genuinely signed cancellation would have to be found.

## PCR6. Local/source faces and next obligation

Everything above has one common starting time, one common terminal time, one state row, and conservative whole-space futures. A local stopped solution must retain its exit record and use an additive test with the relevant boundary data; a nominal terminal payoff cannot replace an overshooting exit value. A nonzero profile source contributes its exact actual and reference integrals to (PCR6). Random incoming times and history-dependent physical rows need their own conditioned construction, including a common reference terminal component. These interfaces are not inferred here.

Next executable action: test (PCR7)'s paired sign-cancellation residual on the actual normalized two-anchor failure package. A useful test must distinguish genuine changes of the coarse profile from tiny lacunary oscillations; absolute curvature or absolute drift is stronger than this residual and can lose the required cancellation. The full original-energy-to-reference-occupation step remains open.

