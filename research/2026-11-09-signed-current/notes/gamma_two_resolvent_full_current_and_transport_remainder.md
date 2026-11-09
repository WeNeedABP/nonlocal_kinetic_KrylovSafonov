# Gamma-two replacement in the complete copied current

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: GTR.
Status: **exact weak replacement and a finite-floor entropy identity;
two explicit unrestricted-current obligations remain**.

PSCOMP showed that the positive second-resolvent remainder in PSO is
absorbed by the full physical collision action in that periodic
family. This note identifies the exact general replacement. The new
collision prior is the actual gamma-two arrival law. Its conditional
rate is positive, but its coefficient covariance and a transport
commutator remain. They are not set to zero by resolvent positivity.

## 1. Actual capped law, fixed birth, and conventions

Use one actual common time-inhomogeneous kinetic family with
`lambda<=q(t,z,w)<=Lambda` and `q(t,z,w)=q(t,z,-w)`. Include physical
time in its state. At a fixed time T freeze the TRUE time and phase.
Before T its generator is

    G=T_0+L_q,          T_0=partial_t+v.grad_x,

and at the cap its generator is zero. Write
`T^T=1_(t<T)T_0`, `L_q^T=1_(t<T)L_q`, so `G=T^T+L_q^T`.
The fixed tagged birth B is supported in an interval `[a,b]` with
`b<T`; no part of B is differentiated when h changes. Its original
immutable tag and the actual common physical law remain unchanged.

Let the COMPLETE exponential and gamma-two arrivals be

    mu=B R_h^T,       nu=B(R_h^T)^2,
    P=mu C_tau,       Q=nu C_tau.                         (GTR1)

The common observation C_tau is TFV's fixed-Student reflected kinetic
copy, with amplitude `0<A_0<lambda`. It preserves physical time,
including the terminal atom. All following h derivatives hold this
copy, q, B, and T fixed. All tau derivatives hold h fixed. The
combined direction is `partial_tau-partial_h`, corresponding to
the local schedule `h'(tau)=-1`, not to a general increasing schedule.

For the entropy identity below, take `1<sigma<2`, compact incoming
and receiving source supports as in QSR/PSO, finite initial first
velocity moment, and fixed positive copy age. Choose the fixed
Student noise with finite first moment. These assumptions give an
unambiguous global physical-time chain rule without a first-moment
cutoff error. They are a scope restriction, not a restriction silently
imposed on the target. The operator identities themselves hold for
every sigma on any common smooth generator core on which their
displayed pairings exist; no all-sigma entropy passage is asserted
here without its own kinetic cutoff argument.

## 2. The exact reflected-copy commutator

On uncapped functions define

    K_tau=[T_0,C_tau]=T_0 C_tau-C_tau T_0.

For a smooth test f this is explicitly

    K_tau f(t,z)
       =-int y_v.grad_x f(t,z+y) k_tau(y)dy.           (GTR2)

TFV's reflected PDE is exactly

    partial_tau C_tau=K_tau+A_0 C_tau L_nu.           (GTR3)

The sign in GTR2 follows by differentiating the kernel, not by
declaring the sheared Student factor stationary. Because C_tau
preserves time, capping gives

    partial_tau C_tau
      =[T^T,C_tau]+A_0 C_tau L_nu+1_(t=T)K_tau.       (GTR4)

The last term is real: the physical cap is frozen, whereas the
independent observation still changes with tau.

Resolvent algebra gives

    partial_h mu=nu G,
    mu G=(mu-B)/h,       nu G=(nu-mu)/h.              (GTR5)

Combining GTR4--5 yields the weak signed-measure identity

    (partial_tau-partial_h)P
      =-P T^T+A_0 P L_nu-nu L_q^T C_tau
        -(nu-mu)T^T C_tau+mu_cap K_tau.               (GTR6)

For example, the two latent transport terms are
`mu T^T C_tau-nu T^T C_tau`; the output term is
`-mu C_tau T^T`. This directly checks both signs. Equation GTR6
keeps the COMPLETE arrivals. The terminal term has not been replaced
by an interior density or by a zero boundary condition.

## 3. A legitimate posterior chain rule at a fixed positive floor

Put `u=dP_1/dP`, and for a signed tagged measure or a legal generator
pairing write

    L_u(H)=sum_i int (i-u)^2 dH_i.

The perspective chain rule gives

    (partial_tau-partial_h)Risk(P)
       =L_u((partial_tau-partial_h)P).                (GTR7)

Here is a sufficient regularity justification in the scope of
Section 1. Interior arrival densities satisfy their actual linear
occupation equation with inflow B/h. After phase convolution, the
collision action is L1 in phase and time: increment evenness puts
two derivatives on the fixed positive copy for small marks, and
the full large-mark rate is finite. The transport flux is L1 after
one phase derivative because the actual velocity and the chosen
copy have finite first moments. Thus the convolved colored densities
are locally absolutely continuous in physical time with L1
derivatives. The possible birth support edges are retained by that
inflow equation. At every interior time of positive mass, the copy
is strictly positive in phase.

Consequently u has the usual local quotient derivatives, and
`int P|partial_t u|` is bounded by the colored L1 derivatives.
RSE's exact domination `nu<=[1+(T-a)/h]mu` gives the same
integrability with Q at every fixed h. Spatial derivatives are
controlled by positive-floor relative copy scores. These bounds
justify clipping, time regularization, phase cutoffs and their
limits in GTR7. The cap is a separate finite measure, whose h
derivative is explicit. Its test trace is compatible here for a
specific reason: the exponential interior time density at `T-`
is exactly `mu_cap/h`. Stochastic continuity at the deterministic
T and the positive phase copy imply the same identity for the
convolved trace. Hence the CURRENT posterior u has the same
interior left trace and cap version. The generator passage in
GTR5 is therefore legal for its loss. For an arbitrary test with
different left and cap traces one must add the terminal flux
times their difference; such a test is not being silently used.
No derivative of q is taken.

The common output transport vanishes exactly:

    L_u(P T^T)=sum_i int P_i T^T(i-u)^2=0.           (GTR8)

This is the conditional identity `sum_i P_i(i-u)=0`; it is not
an assertion that an arbitrary rough posterior has a forward
semimartingale decomposition. The above integrability is why it
may be used with this time-dependent posterior at a fixed floor.

## 4. Exact gamma-two collision decomposition

Write `P^o,Q^o` for the interior restrictions, and let
`v_Q=dQ_1^o/dQ^o`. At an interior observed point o retain the
ACTUAL gamma-two colored coefficient measures

    Q_i^q(o,w)=((q(t,.,w)nu_i^o)*k_tau)(o),
    bar q_Q=(Q_0^q+Q_1^q)/Q^o,
    c_Q=Q_1^q/Q^o-v_Q bar q_Q.                      (GTR9)

In particular `lambda<=bar q_Q<=Lambda`. This is not a new
physical row and it is not independent of the hidden tag merely
because q is one common pointwise coefficient. Let

    Delta_wu(o)=u(o+(0,w))-u(o),
    D_u(H)=int H(do)int |Delta_wu(o)|^2 nu(dw).

Moving the actual collision generator onto the loss gives exactly

    -L_u(nu^o L_q C_tau)+A_0 D_u(P^o)
      =-int Q^o int (bar q_Q-A_0)|Delta_wu|^2 nu(dw)
       +2int Q^o int c_Q Delta_wu nu(dw)
       +2int Q^o int bar q_Q(v_Q-u)Delta_wu nu(dw)
       +A_0[D_u(P^o)-D_u(Q^o)].                    (GTR10)

Indeed the increment of `(i-u)^2` is
`-2(i-u)Delta_wu+(Delta_wu)^2`, and
`sum_i Q_i^q(i-u)=Q^o[c_Q+bar q_Q(v_Q-u)]`.
Every linear-increment integral is increment-even paired, or is
the limit of symmetric mark cutoffs. The full receiving tails
remain. No receiving evaluation of the original q is introduced.

Combining GTR6--10 proves the complete finite-floor identity

    (partial_tau-partial_h)Risk(P)
       = the four terms on the right of GTR10
         +K_h+E_cap,                                (GTR11)

where the exact remaining terms are

    K_h=-L_u((nu-mu)T^T C_tau),
    E_cap=A_0 D_u(P_cap)+L_u(mu_cap K_tau).          (GTR12)

This is the desired positive-rate replacement of the ENTIRE
collision/source/age calculation. Its collision prior is gamma-two,
and the retained negative square has coefficient at least
`lambda-A_0`. It is not yet a favorable inequality, because the
other displayed terms do not all have a sign.

## 5. Which replacement errors the existing source estimates pay

For QSR's compact true product source and original initial tag,
at a fixed positive copy floor,

    J(Q|P)=int Q|v_Q-u|^2=O_tau(h^(1+gamma)),
    ||P-Q||_TV=O_tau(h),                            (GTR13)

with gamma>0 and the already retained true cap errors. The first
estimate includes the gamma-two own posterior; it is not a
comparison under an arbitrarily recolored birth.

Positive-floor relative second scores and increment evenness give

    |2int Q^o int bar q_Q(v_Q-u)Delta_wu nu(dw)|
         <=C_tau sqrt(Q^o(1) J(Q|P))=o(1),

    |A_0[D_u(P^o)-D_u(Q^o)]|
         <=C_tau ||P^o-Q^o||_TV=O_tau(h).           (GTR14)

For the genuine copy one may keep its explicit second-score clock
`C/tau` in place of C_tau in these two bounds. This does not
make a simultaneous h(tau) schedule automatic.

With the fixed birth buffer, the cap masses are at most

    mu_cap(1)<=B(1)e^(-(T-b)/h),
    nu_cap(1)<=B(1)[1+(T-a)/h]e^(-(T-b)/h).

GTR2 and positive-floor scores therefore give
`|E_cap|<=C_tau B(1)e^(-(T-b)/h)` in the stated first-moment
scope. If a cap h derivative is displayed separately, its
corresponding factor h^(-2) must also be retained. The cap was
kept exactly in GTR6 and GTR12 before this bound was used.

There are two genuinely remaining objects:

1. The SAME gamma-two coefficient covariance
   `2int Q^o c_Q Delta_wu`, not a coefficient averaged under
   the birth or exponential prior.
2. The transport/prior commutator K_h. Writing
   `T^T C_tau=C_tau T^T+[T^T,C_tau]` makes it

       K_h=2int Q^o(v_Q-u)T_0u
             -L_u((nu-mu)[T^T,C_tau]).             (GTR15)

The time derivative in GTR15 exists at each fixed h under Section
3, but no uniform bound sufficient to pair it with the small
refit in GTR13 has been proved. The elementary domination grows
like 1/h and cannot be suppressed in a small-age argument.
Boundedness of a copied score in phase does not bound this physical
time derivative. The commutator uses the same prior difference;
its sign has not been changed by passing to a different law.

## 6. Relation to the periodic cancellation and next exact gate

In PSCOMP's periodic velocity-only family the collision-tested
coefficient measure for gamma-two arrivals has leading constant
`bar g=mean(R^2q)>=lambda`. Its gamma-two coefficient covariance
vanishes in that limit. The complete transport/prior term in
GTR12 also has zero leading contribution after the product-source
time identity is used. Thus GTR11 reduces precisely to

    -(bar g-A_0)D_nu(B C_tau)+o(1),

in agreement with PSCOMP. This confirms that the second-increment
obstruction alone was stronger than needed in that family.

For arbitrary source, time, position and mark dependence, a positive
Markov average of q does not remove either remaining object in
Section 5. A useful next estimate must keep their sum with the
negative gamma-two square, and exploit the actual product birth or
the native common-field transport. Merely declaring an effective
elliptic coefficient would omit c_Q and K_h. No global decreasing
age schedule, arbitrary-sigma entropy passage, or target theorem is
asserted here.

## Exact sources

- MRA, `changing_mean_age_copied_resolvent_and_prior_commutator.md`,
  `2e6bf3bf6cf8aa7730627a47fee37f1771f4f072`.
- TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
  `68c81526cb857e6d7cbc8a123e24260e9ea595f0`.
- QSR v2, `quantitative_copied_source_refit_from_time_regular_birth.md`,
  `021ee2f2971ff65903a2f6c544bf7c9f722fa710`.
- PSCOMP, `periodic_source_complete_current_and_scale_cancellation.md`,
  `e68f74725755d1543aa68749abccdf607c4d6816`.
- RSE, `complete_resolvent_scale_markov_and_posterior_energy.md`,
  `efc2329ebdb49d3d6bd016154da3709ecf9ffa05`.
