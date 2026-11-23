# PHI35 — Pathwise finite extended height and the remaining crossing trace

20 November 2026. Author: `/root/original_law`.
**Written auxiliary theorem and scoped diagnostic; independent review
requested. The unrestricted target remains open.**

This note upgrades EHT35's source occupation trace to a maximal trace on
actual limiting original paths. It then checks a tempting one-dimensional
conclusion. Pathwise finite phase height, full receiving-fibre bounds in
ordinary time, and even ordinary-time absolute velocity curvature do NOT by
themselves exclude two continuous position paths crossing at a single time.
The diagnostic is not a solution of the target PDE and does not purport to
realize the full native envelope family.

Complete current inputs read: EHT35
`original_scaled_envelope_height_compactness.md`,
`503304cdeba4d06b37e77bf1321ab7586672034a`; SBC35
`original_strict_baseline_contact_curvature_and_transport.md`,
`b1bf83db9d341891253d42177bf2625f3bafebc7`, and its root audit;
the literal ZBU32 source `13364903477669cc33c67f721b252a011b191c57`;
and `docs/research/APPROACHES.md` at the base commit, especially A07's
ordinary-time versus singular crossing trace warning. The new maximal
argument uses EHT's joint liminf, not an unproved continuity of the changing
native fields.

## 1. Actual path and height assumptions

For each n retain an ACTUAL original kinetic path

    Z_n=(X_n,V_n),      X_n(t)=X_n(0)+integral_0^t V_n(r)dr,

whose velocity jump compensator has an adapted even row k_n with

    lambda<=k_n(t,omega,w)<=Lambda,
    nu(dw)=|w|^(-d-sigma)dw,        0<sigma<2.

No Markov uniqueness or regularity in the source is needed for the
tightness statement below. We use the already constructed original laws;
this note does not construct a new law or change its row.

Let F_n>=0 be its ORIGINAL full-receiver classical height and assume on
each declared compact source stop

    (partial_t+v.grad_x+L_(k_n))F_n <= A,
    F_n(0,Z_n(0))<=C_init+o(1).                              (P1)

The constants may first be local in the source compact. The global maximal
constant below requires A and C_init uniform over an exhausting sequence of
source compacts. The weaker almost-sure local finiteness needs only a finite
constant on each such compact. Use actual values at every true exit,
including a jump overshoot. Nonnegativity includes those receivers.

For every positive integer c, let h_n^c be EHT's normalized envelope height
on the same original calendar, and suppose the EHT diagonal subsequence has
been chosen on compact phase and interior time exhaustions. Its conclusions
give

    0<=h_n^c <= (1-exp(-epsilon_n F_n/2))/epsilon_n
                    <=F_n/2,                              (P2)

and, for the specified lower-semicontinuous original-time representative,

    h^c(t,z)<=liminf_n h_n^c(t_n,z_n)
           whenever (t_n,z_n)->(t,z) in the interior.        (P3)

Write h^infinity=sup_c h^c. The same statements apply independently to each
native colour. A common-majorant curvature family and all contact legality
conditions remain the EHT premises.

## 2. Uniform tightness of the original paths

Here is a direct useful estimate, to make the path-convergence premise
concrete. For any stopping time S, any sufficiently short delta>0 and r>0,
bounded-row jump splitting gives

    P(sup_(0<=u<=delta)|V_n(S+u)-V_n(S)|>r | F_S)
                                      <=C delta r^(-sigma). (P4)

Enlarge the numerical constant if necessary when the right side exceeds
one. Marks larger than a fixed fraction of r have total rate at most
C r^(-sigma), so their occurrence costs C delta r^(-sigma). The compensated
smaller marks form a square-integrable martingale, with conditional bracket
at most C delta r^(2-sigma). Doob's square inequality gives the same bound
after division by r^2. Evenness removes the finite-annulus drift; no first
moment at infinity is assumed. A fixed-factor decomposition of the event
handles the sum of the two pieces.

The identical split on the entire interval [0,T] gives

    P(sup_(0<=t<=T)|V_n(t)-V_n(0)|>R)<=C T R^(-sigma).       (P5)

Thus compact initial laws give compact containment and the usual stopping-
time increment criterion for tightness of V_n in the cadlag J1 topology.
The integral relation gives tightness of X_n in the uniform topology. More
explicitly, on {sup|V_n|<=R}, X_n is R-Lipschitz, and (P5) removes the
complement. These elementary estimates also permit a common subsequence
for a pair of original laws. If the two prelimit paths are taken independent,
their product laws have independent limits.

After subselection one may therefore use a Skorokhod representation with

    V_n -> V in J1,             X_n -> X uniformly,
    X(t)=X(0)+integral_0^t V(r)dr.                           (P6)

The integral limit follows from J1 convergence: the paths are eventually
uniformly bounded, and they converge pointwise at every continuity time of
the limiting cadlag V, hence almost everywhere in time. No convergence of
the source coefficients is needed for P6 or the maximal argument.

## 3. The original nonnegative height supplies the maximal budget

Stop at a true source exit tau_n or at T. The stopped process

    F_n(t wedge tau_n,Z_n(t wedge tau_n))
                          +A[T-(t wedge tau_n)]

is a nonnegative supermartingale under (P1). One can prove the same claim by
localized Dynkin at the first height crossing; all exit values are original
full receiver values. Consequently, for every M>0,

    P(sup_(0<=t<=T wedge tau_n)F_n(t,Z_n(t))>M)
                                  <=[C_init+A T+o(1)]/M.   (P7)

This estimate does not require a uniform bound on the classical maximum of
F_n, and it is not an assertion of uniform integrability of that maximum.

## 4. The joint liminf gives the correct maximal trace on a limit path

Fix a compact time interval I strictly inside the EHT time domain. Work
first on a limiting event where the entire phase path stays in a fixed
compact K, and use a slightly larger prelimit source compact K1. Under P6,
for all sufficiently large n the prelimit path stays in K1 as well. Its
true K1 exit therefore occurs after T on that event.

The J1 convergence supplies increasing time changes lambda_n with

    sup|lambda_n(t)-t|->0,
    sup|V_n(lambda_n(t))-V(t)|->0.

The X convergence and bounded velocities give the same convergence for the
full phase points. For every fixed c and EVERY t in I, P3 therefore gives

    h^c(t,Z(t))
       <=liminf_n h_n^c(lambda_n(t),Z_n(lambda_n(t)))
       <=(1/2)liminf_n sup_(0<=u<=T)F_n(u,Z_n(u)).            (P8)

The same right side works for all c and t. Taking both suprema yields

    sup_(t in I) h^infinity(t,Z(t))
       <=(1/2)liminf_n sup_(0<=u<=T)F_n(u,Z_n(u))            (P9)

on that compact path event. This does not pass a discontinuous native field
through weak convergence. It uses the joint lower-envelope convergence
already proved for each fixed envelope parameter, followed by countable
parameter monotonicity.

The supremum is measurable. Indeed h^infinity is jointly lower
semicontinuous, and Z is right-continuous. At every t before the right time
endpoint, h^infinity(t,Z(t)) is no larger than the liminf along rational
times decreasing to t. Include the right endpoint separately. Thus a
countable rational supremum gives the same supremum.

Fatou's inequality applied to (P9), together with P7 and then exhaustion of
the path compact, proves the maximal trace when A is uniform:

    P(sup_(t in I) h^infinity(t,Z(t))>H)
                              <=[C_init+A T]/(2H), H>0.   (P10)

To see the strict-threshold detail, on {sup h^infinity>H}, P9 implies that
the prelimit maximum eventually exceeds 2H. The same inequality with any
slightly smaller threshold, followed by a limit, gives P10 if an endpoint
convention is needed. If the constants are only local, the localized
version on {Z[0,T] subset K} has the corresponding finite constant. Sending
H to infinity there and then exhausting K still proves

    sup_(t in I) h^infinity(t,Z(t)) < infinity almost surely. (P11)

Only interior time intervals are claimed. EHT did not supply an entrance
trace, and P11 does not create one. A pair of paths satisfies the two
versions of P11 simultaneously almost surely.

## 5. What the full jump floor gives after a pathwise trace

If the limiting original law is additionally represented with a jump
compensator bounded below by lambda nu (for instance after the separate
usual relaxed-characteristic passage), P11 has a direct consequence. A
path almost surely never jumps to a point where its own h^infinity is
infinite on an interior compact interval. The compensator identity for the
nonnegative Borel indicator of that event therefore gives

    h^infinity(t,X_t,V_(t-)+w)<infinity
       for dt times P times nu-almost every (t,omega,w).    (P12)

One first restricts to a finite mark annulus and compact source interval,
then exhausts both; the lower row bound removes the coefficient. This is
ordinary-time full receiving-fibre finiteness. It is NOT a receiving trace
at a prescribed random crossing time of two continuous position paths.
The maximal argument P8--11 itself did not need the extra characteristic
passage stated in this paragraph.

## 6. A crossing diagnostic with integrable full velocity curvature

The following exact construction isolates the missing implication. It is
an extended-height geometry on two deterministic paths, not a native
classical PDE example or an actual bounded-row jump law.

Take d=1, any 0<sigma<2, time -1<=t<=1, and set

    Z_0(t)=(t,1),                Z_1(t)=(-t,-1).

Their continuous position coordinates cross at t=0. Set

    Phi(y)=log[(y+y^(-1))/2] for y>0,
    Phi(y)=infinity otherwise,
    r(t)=|t|^(1/2).

For t unequal to zero define

    H_0(t,x,v)=Phi(x/t)+log[1+(v-1)^2/r(t)^2],
    H_1(t,x,v)=Phi(-x/t)+log[1+(v+1)^2/r(t)^2].              (P13)

At t=0 define H_0(0,0,1)=H_1(0,0,-1)=0, and define every other
value of the corresponding H_i there to be infinity. These nonnegative
extended functions are jointly lower semicontinuous. At t unequal to zero
the finite domains are open and Phi blows up on their spatial boundary.
At t=0, if x stays away from zero then Phi diverges as |x/t| grows; if v
stays away from the own velocity, the logarithmic velocity term diverges.
At the sole own finite point, nonnegativity proves lower semicontinuity.

The finite phase regions of H_0 and H_1 are disjoint at every time, while

    H_i(t,Z_i(t))=0 for every t.                            (P14)

For every nonzero t and each compact receiving velocity ball, the complete
receiving fibre at the own path position is finite, and

    integral_(|u|<=R) H_i(t,X_i(t),u)du
                                      <=C_R[1+|log|t||].   (P15)

This is integrable through the crossing time. At the own source the paired
velocity increment is nonnegative and equals

    delta_w^2 H_i(t,Z_i(t))=2 log[1+w^2/r(t)^2].

The change of variables w=r(t)y gives the exact full-tail curvature scale

    integral |delta_w^2 H_i(t,Z_i(t))| |w|^(-1-sigma)dw
          =C_sigma r(t)^(-sigma)=C_sigma |t|^(-sigma/2).   (P16)

The constant is finite: the integrand behaves like |y|^(1-sigma) near zero
and log|y| |y|^(-1-sigma) at infinity. Since sigma<2, P16 is integrable in
ordinary time through t=0. All large receivers are retained. At each own
source with t unequal to zero, both phase derivatives vanish and

    (partial_t+v partial_x)H_i(t,Z_i(t))=0.                 (P17)

Thus even zero own path height, ordinary-time full absolute velocity
curvature, and ordinary-time material variation can coexist with this
spatial crossing. At the crossing itself the opposite velocity receiver
has infinite height, which is exactly the unpriced singular trace.

### Quantitative phase separation also survives

This example has more than set-theoretic phase segregation. Suppose at a
common time H_0(t,a)<=M0 and H_1(t,b)<=M1, and put M=M0+M1. For t unequal
to zero, the definition of Phi gives

    |x_a-x_b|>=|t| exp(-M/2),
    |v_a-v_b|>=2-2 |t|^(1/2) exp(M/2).                    (P18)

If |t|^(1/2)<=exp(-M/2)/2, the velocity distance is at least one.
Otherwise |t|>exp(-M)/4, so the spatial distance is at least
exp(-3M/2)/4. Therefore, for the native kinetic distance d_0,

    d_0(a,b)>=c_sigma exp[-C_sigma M].                     (P19)

The t=0 case has velocity distance two. Multiplying both heights by a
suitable fixed structural constant makes their pair lower bound at least
any prescribed fixed multiple of log(1/d_0), up to an additive constant.
Consequently logarithmic phase separation is insufficient to turn P14 into
same-time spatial separation.

## 7. Exact scope and next executable obligation

P10--11 are a genuine new way to sample the canonical EHT heights on changing
original paths, including all interior path times. Their premise is the
original nonnegative height source bound, not a contact-pushforward budget.

Two further exact predecessors were recovered and read during this check:
OCC28 v2, `research/2026-11-17-evening-continuation/notes/material_optional_phase_approach_and_crossing_capacity.md`,
blob `00fbd8098b5e1de5db9ad162782bb52ec5c7c87c`, already proves optional
native phase-approach capacity and a fixed-terminal original-overlap
criterion after a position crossing. RCL32,
`research/2026-11-19-morning-continuation/notes/receiving_randomized_crossing_level_source_domination.md`,
blob `aedc363fa189b64c09dce2145bec46da37557fa7`, proves a lawful same-time
randomized crossing receipt and retains its inverse-level-width curvature
cost. The general position-versus-phase warning is therefore not new here.
The additions are the EHT canonical-height maximal trace and the explicit
extended-height diagnostic retaining integrable full curvature for every
sigma<2.

P13--19 do not satisfy all native PDE hypotheses, are not asserted to come
from the EHT globally finite fixed-parameter envelopes, and do not refute a
more refined crossing argument. They show precisely why pathwise finite
phase height plus the ordinary-time resources alone does not complete it.

To obtain a one-dimensional crossing contradiction, one still needs a
receiving-fibre height or native colour trace on the ACTUAL spatial crossing
measure, or another argument that forces finite height at the common
position and a common velocity. A time-integrated bound with the locally
integrable scales in P15--16 cannot simply be evaluated at the crossing.
This is the concrete remaining mathematical test; no claim of a one-
dimensional target resolution is made.
