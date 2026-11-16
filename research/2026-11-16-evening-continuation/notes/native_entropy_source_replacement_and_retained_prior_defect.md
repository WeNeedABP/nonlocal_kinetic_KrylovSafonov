# Entropy replacement at a true source retains its prior defect

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **ESR26**, version 1.
Status: complete elementary source-replacement identities and conditional
noise estimate; independent audit requested.
Scope: the SAME incoming measure and ordinary predictor are retained.
This note does not prove HEB7 or LBE15.

The NET26 entropy-work improvement pays a useful native replacement cost:
source fidelity times a logarithmic ordinary-posterior floor. That cost
does not equal the incoming source entropy. The latter retains the
relative entropy of the incoming values against the ORDINARY predictor,
including the old-prior/true-anchor discrepancy already isolated by LBE
and FBC. The exact distinction below also identifies the special
conservative reset case, where the two spatial colored outputs agree.

## 1. A common ordinary predictor gives a logarithmic replacement cost

Let Q be a finite incoming measure of total mass M_Q, carrying an
immutable bit I, a value U in [0,1], and an observed output y. Let
p(y) belong to (0,1); it is a predictor fixed from an ORDINARY
population, not refitted under Q. Put

    phi(a)=a log a+(1-a)log(1-a),
    h(a)=-phi(a),
    d(a|p)=phi(a)-a log p-(1-a)log(1-p),
    e_Q=int |U-I|dQ.

At every point there is the exact identity

    d(I|p)-d(U|p)=h(U)+(U-I)log[p/(1-p)].           (ESR1)

Since I is binary, h(U)=h(|U-I|). Therefore

    |int d(I|p)dQ-int d(U|p)dQ|
      <=M_Q h(e_Q/M_Q)
         +int |U-I| |log[p/(1-p)]|dQ.             (ESR2)

Zero-mass conventions are literal: if M_Q=0 every term is zero.
There is no normalization by a small color or birth-time fiber.

In particular, if m<=p<=1-m, 0<m<=1/2, then

    replacement cost
      <=M_Q h(e_Q/M_Q)+log((1-m)/m)e_Q.            (ESR3)

Thus a polynomial lower bound m>=c epsilon^k on a retained compact
output set gives an O(e_Q[1+log(1/epsilon)]+
e_Q log(e M_Q/e_Q)) cost there. This is a bound for the DIFFERENCE
in ESR1, with the same predictor in both terms.

## 2. A precise Student-floor interface, including the output tail

Here is one sufficient floor statement, separate from any native
application. Let P_0,P_1 be finite positive spatial measures on R^n,
P=P_0+P_1 with mass at most M. Assume

    P_i(B_R0)>=c_i>0,    i=0,1.                    (ESR4)

Observe with the fixed Student kernel

    k_epsilon(z)=c epsilon^(-n)
                   (1+|z|^2/epsilon^2)^(-m/2),
    m>n,  0<epsilon<=1.

Let p_i=P_i*k_epsilon, p=p_0+p_1 and u=p_1/p.
For z in B_R0,

    k_epsilon(y-z)>=c_(R0,m) epsilon^(m-n)<y>^(-m),

whereas p(y)<=C M epsilon^(-n). Hence

    min(u(y),1-u(y))>=c_* epsilon^m <y>^(-m),
    |log[u/(1-u)]|
          <=C_*+m log(1/epsilon)+m log<y>.         (ESR5)

The constants retain M,c_0,c_1 and R0. If these quantities vary
with physical time, their ACTUAL ratios remain in the estimate;
they are not silently replaced by structural constants.

Suppose in addition the incoming Q has, for one beta>0,

    int <y>^beta dQ<=K_beta<infinity.              (ESR6)

Write f=|U-I|<=1. Conditional Jensen on the finite measure f dQ
gives, when e_Q>0,

    int f log<y>dQ
       <=(e_Q/beta)log[(int f<y>^beta dQ)/e_Q]
       <=(e_Q/beta)log(K_beta/e_Q).               (ESR7)

Combining ESR2, ESR5 and ESR7 proves the full-output replacement bound

    cost <=M_Q h(e_Q/M_Q)
       +e_Q[C_*+m log(1/epsilon)
                    +(m/beta)log(K_beta/e_Q)].    (ESR8)

The moment premise is explicit. Without ESR6, the retained tail term
in ESR2 is still the legal formula. A compact-output restriction must
retain the discarded incoming entropy; it is not a full-tail proof.

For a time-dependent source, apply the same formula to its integrated
measure dt Q_t when the floor constants and moment bound are uniform,
or retain their displayed time-dependent costs. No derivative of the
ordinary posterior or of U occurs in this replacement estimate.

## 3. The positive baseline is not paid by replacement

Let q(y)dy be the output marginal of Q, and put
v_U(y)=E_Q[U|y]. Conditional centering gives exactly

    int d(U|p)dQ
       =int q(y){
           E_Q[phi(U)|y]-phi(v_U(y))
                     +d(v_U(y)|p(y))}dy.          (ESR9)

The first summand is the incoming population's OWN conditional
entropy defect. The second is the relative entropy of its mean
against the ordinary predictor. Both are nonnegative.

For U=I, the first summand is h(v_I), so ESR9 becomes

    int d(I|p)dQ
       =int q h(v_I)+int q d(v_I|p).              (ESR10)

This is precisely the unregularized form of LBE11's
exit-entropy plus exit-versus-live Bregman defect. The second
term does not vanish when incoming own classification is perfect.

For the simplest exact test, take p=1/2 and U=I=1 on an
incoming probability space. Then

    e_Q=0,      h(v_I)=0,
    int d(I|p)dQ=int d(U|p)dQ=log 2.              (ESR11)

The predictor already has a fixed positive floor. Thus a stronger
noise floor cannot repair this algebraic deficit. ESR3 has zero
right side because it correctly compares two EQUAL positive
cross entropies; it does not bound either cross entropy itself.

This is the existing LBE13 mechanism expressed with the native-field
replacement retained, not a new actual-law counterexample.

## 4. Refitting the ordinary predictor is a separate operation

Let P be an ordinary finite measure carrying the same fields U,I.
Its observed means are u_U and u_I. Incoming means are v_U,v_I.
After applying ESR1 with the COMMON predictor u_I, changing the
U predictor to u_U adds the exact term

    R_(Q;P)=int q(y){
        v_U log(u_I/u_U)
          +(1-v_U)log[(1-u_I)/(1-u_U)]}dy.         (ESR12)

Equivalently,

    R_(Q;P)=int q{
         d(u_I|u_U)
        +(v_U-u_I)[logit(u_I)-logit(u_U)]}.        (ESR13)

The first mean difference is measured under q, and
v_U-u_I=(v_U-v_I)+(v_I-u_I) includes the incoming-versus-ordinary
BIT-prior difference. Ordinary fidelity

    e_P=int |U-I|dP

only gives int p |u_U-u_I|<=e_P. It gives neither the corresponding
q-weighted estimate nor control of v_I-u_I. A Student floor bounds
the logarithms in ESR12; it does not change those weighting facts.

No source-to-ordinary density estimate is inferred from the mere
positivity of the smoothed ordinary density. This is the same
distinction retained by NET Section 7, BWT25/JET14 and FBC8--10.

### A useful special case: conservative spatial resets

Suppose the ordinary and incoming COLORED spatial output measures
coincide:

    Q_i^Y=P_i^Y,     i=0,1.                       (ESR14)

Then q=p and v_I=u_I. This is true for a genuine constant-rate
velocity reset after normalizing its fixed rate, when the
observation is spatial only and I is unchanged by that reset.

Assume first both ordinary means u_I,u_U lie in [m,1-m].
Their Bernoulli divergence satisfies
d(u_I|u_U)<=2 L_m |u_I-u_U| with
L_m=log((1-m)/m), by the bounded derivative of phi on that interval.
Also |logit(u_I)-logit(u_U)|<=2L_m. Consequently ESR13 gives

    |R_(Q;P)|<=C L_m(e_P+e_Q).                    (ESR15)

Together with ESR3,

    |int d(U|u_U)dQ-int d(I|u_I)dQ|
       <=M_Q h(e_Q/M_Q)+C L_m(e_P+e_Q).           (ESR16)

Under ESR14 the ordinary and incoming masses are identical.
No artificial inverse source mass occurs. For a noncompact Student
floor, the corresponding log-output weighted errors must also be
retained as in ESR7; ESR16 is stated only with its actual constant
floor.

This special case does not pay the true-anchor defect: true exit
and live measures do NOT satisfy ESR14. For the immutable bit, a
conservative spatially invisible reset already has ZERO net
entropy source, since its incoming entropy in ESR10 is exactly
the outgoing ordinary entropy. This agrees with BWT's exact reset
accounting. The fresh velocity variance belongs to its separate
velocity-pressure equation.

## 5. The time-integrated chain retains the same boundary term

For an evolving ordinary population with literal births B_t and
true removals L_t, the perspective chain has source contributions

    +int d(U|u_U)dB_t
    -int d(U|u_U)dL_t.                            (ESR17)

This follows by differentiating the homogeneous entropy defect;
the ordinary mean u_U is held at the CURRENT ordinary population
in each source action. The incoming or exiting mean is not
substituted for it.

Native harmonic entropy production, including NET14--16's
O(d log(1/d)) full physical jump work, belongs to the interior
chain. It is a different measure from either term in ESR17.
Replacing U by I with a common predictor costs ESR2, but leaves
ESR9--10 at the source or exit. Refitting the predictor adds
ESR12. Integrating physical time retains these terms with their
true signs; it does not make their priors coincide.

In the LBE true-anchor ensemble the exit own entropy is already
paid by native fidelity. ESR10's second term is exactly the
remaining exit-versus-live defect. A sufficient estimate is still
LBE15, timewise or on every subinterval with the same error
measure. The full-window source entropy chain alone supplies no
such upper bound.

Accordingly the logarithmic source-replacement cost can be made
small in a legal regime d log(1/epsilon)->0 once its stated floor
and tail hypotheses are checked. It does NOT by itself improve
the native noisy spatial decoder estimate C/log(1/epsilon):
the positive prior-defect baseline remains in the identity.
Any improvement needs new dynamic information about that baseline,
not a stronger estimate of the replacement error.

## Exact provenance

- NET26 v1, notes/root_unregularized_binary_entropy_current_transfer.md,
  e2a6dafda306a8d224565d8c3f4109178512939b; independently audited
  at 17889df9aad808715b5e2254a2e232c217e6f231.
  Native full entropy work is used only at its exact interior scope.
- LBE v1, research/2026-11-16-continuation/notes/
  native_live_bayes_entropy_collision_bound_and_terminal_prior_defect.md,
  be9aeab9a924aa015c31f7709c6ef603f539b709, Sections 4--6 read completely:
  exact live/exit priors and the open timewise LBE15.
- HEB v1, research/2026-11-16-continuation/notes/
  native_hinge_entropy_balance_and_timewise_reference_gate.md,
  1f9a611696652bb792203a8d526f492b6f70ba13, read completely:
  the required timewise sign and its true-anchor boundary.
- FBC, f365163bbcd0e11eee275c8eab692cdbf229a6d2, Section 3:
  actual receiving prior, exact finite source action and no
  double-counting of a source channel.
- BWT v1, 3c8efae762f1364800c55472b0080414348be039,
  Sections 6--7: literal external source trace and the zero
  conservative-reset bit-entropy contribution.
- CFL, research/2026-11-10-transport/notes/
  clipped_native_curvature_and_direct_linear_spatial_fidelity.md,
  78b977763852b4f062973019e640907d09d831bd:
  the existing logarithmic same-decoder spatial fidelity rate,
  previously read completely in this continuation.
- SAO v2, 558319b8c7a2717d6a96528aabb255342328ba8a:
  independent cap-only obstruction, explicitly snapshot scope.
  ESR does not strengthen that obstruction to the native dynamics.

Root proposed testing the NET entropy budget at the actual incoming
source with a polynomial Student floor. ESR1--8 give the exact
replacement price; ESR9--17 retain the term that price does not pay.
