# MLA36 — The mixed-label action value retains the per-contact coercivity

21 November 2026 UTC. Author: `/root/height_particles`, following
`/root`'s proposal to use native plateaus before averaging contacts.
**Conditional native finite-stage contact theorem for 1<sigma<2;
independent audit requested. The unrestricted target remains open.**

This note completes the finite-atom averaging interface for PLP36 and
IAC36. The label costate, every original receiver, and every individual
action cost are retained. Applying the original-row estimate BEFORE
averaging makes Jensen favorable. The final curvature clock still
does not contradict the native fine lower bound.

## 1. Fixed positive-age band and actual native input

Fix a compact center region and a physical time band on which

    h=T-t in [h_-,h_+],       0<h_-<h_+<infinity.

Use the original HNU35 harmonic field F, plateau label ell, full birth
B_F, and legal original even rows. Thus at legal contacts

    PF<=A-B_F,       S'>=s_*/alpha,
    B_F=integral S'|r'-r|^2 k nu.                       (M1)

Fix a mixing target r_0 in (0,1), epsilon>0, and IAC36's arbitrary
fixed p>1. Write r_*=min(r_0,1-r_0)>0. Choose the fixed structural
gamma in its kinetic action so that the action Hamiltonian is absorbed
by the positive original-row term.

The pure-label witnesses used here have the following precise scope.
For every declared center there is, for each i=0,1, at least one point
in a common compact with ell=i and F<=M_w. HNU35 H17 supplies entire
phase-mean witness measures with EVERY atom having these properties,
so selecting one atom is enough for this weaker premise. No arbitrary
physical-feature target is imposed in this construction.

For a finite classical stage choose smooth global cutoff inputs

    Fhat=chi_j F>=0,
    ellhat=chi_j ell+(1-chi_j)i_ext in [0,1],

with one fixed i_ext in {0,1}, chi_j=1 on the eventual contact compact,
and chi_j supported in the original classical box. The cutoff region
is chosen after that compact is bounded below. At a legal source,

    P Fhat<=P F<=A-B_F.                                (M2)

This follows from equality of the local derivatives and the favorable
same-row comparison Fhat'<=F' at EVERY receiver. The full original
birth B_F remains on the right of M2. If all sending contacts are in a
fixed compact, ellhat' differs from ell' only for |w|>=cR_j, so its
additional label-weight error is at most `C_p |eta|R_j^(-sigma)`.
That actual tail is paid below; it is not set to zero in a finite stage.

## 2. Primal value, dual costate, and preliminary contact compactness

At fixed (t,z), put

    f_z(a)=log(1+epsilon Fhat(t,a))+C_h(a-z),
    E(t,z)=inf_{mu probability, integral ellhat dmu=r_0}
                                             integral f_z(a)mu(da). (M3)

The action is directed TO zero as in LKA36. It is coercive in a.
The witnesses give finite uniform bounds W_i on their respective
f_z values throughout the positive-age band. Consequently

    0<=E<=(1-r_0)W_0+r_0 W_1<=W,
    W=max(W_0,W_1).                                    (M4)

The constrained infimum is attained: bounded cost gives tightness,
the label is continuous and bounded, and the cost is lower
semicontinuous. The lower convex envelope of the cost/label graph
has a supporting line at the interior target r_0. Hence there is a
finite real eta such that

    E=inf_a[f_z(a)+eta(ellhat(a)-r_0)].                 (M5)

The original problem has an optimizer on at most two active atoms,
since their labels need only average to one scalar target. Equivalently,
choose two extreme labels in the compact active set of the supporting
line and interpolate r_0 between them.

Testing M5 at the pure-label witnesses and using E>=0 gives

    -W_1/(1-r_0)<=eta<=W_0/r_0.                       (M6)

Every active atom, irrespective of its weight, therefore satisfies

    0<=f_z(a)=E-eta(ellhat(a)-r_0)<=W+|eta|<=C_(r_*)W. (M7)

In particular its action is bounded, its phase lies in a fixed compact
by LKA K5, and

    Fhat(a)<=[exp(C_(r_*)W)-1]/epsilon.                (M8)

This establishes the contact compact BEFORE choosing the cutoff region
and the late classical source box. Choose that region so Fhat=F and
ellhat=ell at every active atom and on a source neighborhood. The
contact compact depends on the fixed age band, witnesses, epsilon,
and r_*, but not on the late native/classical index.

## 3. Native plateaus and the exact self-budget for eta

Take alpha small after M8. Since the original S is at least s_*/alpha,
every active contact has its original r close enough to zero or one
to lie on a strict plateau. Thus every active ell is EXACTLY 0 or 1,
and all its local derivatives vanish there.

Because r_0 is interior, both labels occur. Let E_i be the common
f_z value of active label-i atoms. M5 gives exactly

    E_0=E+eta r_0,
    E_1=E-eta(1-r_0),
    E=(1-r_0)E_0+r_0 E_1,
    eta=E_0-E_1,
    E_i>=0.                                            (M9)

Consequently

    |eta|<=E/r_*,       E_i<=E/r_*.                    (M10)

The preliminary witness bound was needed to make every atom legal
and to prove the plateau assertion. M10 is the sharper subsequent
self-budget. It cannot be used circularly to justify native plateaus
before that first compactness step.

Choose any optimal probability mu. Its total masses on the two labels
are 1-r_0 and r_0; one can use one active atom of each label. No phase
mean constraint or complete-feature optimizer is being assumed.

## 4. The same bounded weight at every original contact

Freeze the current dual eta and let b=|eta|. At a current center z
following free kinetic motion, consider the original-contact test

    Q(t,a)=log(1+epsilon Fhat(t,a))+C_(T-t)(a-z(t))
                                +eta(ellhat(t,a)-r_0)+b,
    G(t,a)=T_p(exp(Q(t,a)))/T_p(1).                    (M11)

The shifted label term is nonnegative for every receiving label.
Every active atom is a global minimum of Q and hence a global maximum
of the bounded test G. At EVERY active atom,

    Q=E+b,       U=exp(E+b),       b_R=U kappa(U).      (M12)

The same U and b_R occur at all contacts. This is the place where
performing the calculation before averaging matters.

At each legal plateau contact apply PLP36 to the actual full original
harmonic birth in M2. Its label-changing receiving error is bounded by
`C_p alpha |eta| B_F`, plus the explicit cutoff tail
`C_p|eta|R_j^(-sigma)`. On the compact M7--M8, U and eta are bounded;
the positive original coefficient `-partial_F G` has a positive
lower bound. Taking alpha smaller as specified in PLP therefore
absorbs the full first error into half the favorable birth.

After division by G b_R, the cutoff tail is a uniform error delta_j
on this FIXED positive-age band, with delta_j->0 as the classical
cutoff radius increases. Its constant may depend on the fixed band
and contact bound. The strict native order is retained: parameters
and contact bounds, then alpha, then the late classical stage.

IAC36 now applies to the frozen-label original receiving remainder
at each atom. Its exact action Hamiltonian is absorbed at that same
source. Since the original jump generator of G is nonpositive at
its global maximum, the remaining individual contact inequality is

    D_pair[log(1+epsilon Fhat(t,a))+C_h(a-z)]
      +c_1|grad_v C_h(a-z)|^sigma
       <=epsilon A/(1+epsilon Fhat(t,a))
          +(C/(gamma h))[1+C_h(a-z)^(1-sigma/2)]
          +delta_j.                                    (M13)

D_pair moves both a and z by their respective free velocities while
h decreases at unit rate. The local label derivative is zero, so it
does not appear on the left. Every actual label jump has already been
paid; local constancy has not been promoted to global receiver constancy.

## 5. Averaging the contact inequalities

For a small forward physical-time increment, transport the present
active atoms by free flow and keep their weights. Their strict labels
remain i on a sufficiently small source neighborhood, so this is a
feasible competitor for the SAME mean-label target. Therefore the
upper directional derivative of E along a free center characteristic
is at most the average of the material contact derivatives in M13.
At each finite classical stage the compact optimizer set also gives
local Lipschitz continuity of this one-variable value, so this yields
the usual almost-everywhere differential inequality.

Put theta=1-sigma/2 in (0,1/2). Averaging M13 gives the exact form

    D^+ E+c_1 integral |grad_v C_h(a-z)|^sigma mu(da)
      <=epsilon A+(C/(gamma h))
                    [1+integral C_h(a-z)^theta mu(da)]+delta_j. (M14)

Here D^+ is the upper derivative along the free center characteristic.
Since the logarithmic original height is nonnegative,

    integral C_h dmu<=E,
    integral C_h^theta dmu<=(integral C_h dmu)^theta<=E^theta. (M15)

At a phase differentiability point of E, the ordinary envelope
derivative is

    grad_v E=-integral grad_v C_h(a-z)mu(da).

Convexity of |.|^sigma therefore gives, at those points,

    D^+ E+c_1|grad_v E|^sigma
        <=epsilon A+(C/(gamma h))(1+E^theta)+delta_j. (M16)

The stronger contact-average form M14 requires no replacement by
that gradient. The alleged adverse Jensen gap does not occur:
the positive original-row cost was obtained separately at EACH
genuine original contact before taking its average.

Neither eta'(t) nor b'(t) was dropped. They were fixed parameters in
the pointwise original-contact test M11. To differentiate E itself,
one uses the feasible primal transported competitors, whose mean
label remains r_0. M13 differentiates their unshifted f_z cost,
and the fixed eta label term has derivative zero at each plateau
contact. No global time-dependent weight containing |eta(t)| is
being differentiated.

This is a finite-stage contact inequality, uniform on each fixed
positive-age band after the declared native errors are removed.
No unproved global field compactness or stochastic superposition
is needed to state M14--M16. Any use of a limiting viscosity field
would require its own declared limiting construction.

## 6. The native fine lower bound and the remaining mismatch

After the plateaus are established, choose one active atom a_i from
each label. Its own original height satisfies h_i(a_i)<=2F(a_i).
The saved native pair barrier therefore gives a lower separation
controlled by F(a_0)+F(a_1). On the other hand, M10 and LKA K5 give

    d_0(a_0,a_1)<=C h^(1/sigma)
                    [1+(E/r_*)^(1/beta)],             (M17)

with a harmless enlargement of the exponent for the spatial root
term. If E is already comparable to log(1/h), the lower bound below
is immediate. Otherwise the logarithm of the right side of M17
and the native exponential gap imply

    F(a_0)+F(a_1)>=c log(1/h)-C log(2+E)-C.

Because E_i=log(1+epsilon F(a_i))+C_h(a_i-z),

    E>=r_*[log(1+epsilon F(a_0))+log(1+epsilon F(a_1))]
       >=r_* log(1+epsilon[F(a_0)+F(a_1)]).

Thus for sufficiently small h, with epsilon fixed,

    E(t,z)>=r_* log log(1/h)-C_epsilon.                (M18)

All original finite-stage barrier errors must first be removed on
the fixed age band as above. M18 is not inferred from a merely weak
limit of the contact measures.

Dropping the positive term from M16 permits the upper growth
`E=O((1+log(1/h))^(2/sigma))` along a fixed characteristic with a
finite coarse entrance value. That is compatible with M18. Thus the
mixed-label interface is paid, but the retained curvature clock is
not small enough for a contradiction. Improving M14 using its actual
individual action costs, or another native geometric input, remains
an explicit obligation.

## Exact antecedents and development

* HNU35, `research/2026-11-20-duality-contact/notes/envelope_harmonic_native_union_and_uniform_label_contacts.md`,
  `c14aa3b066bac8e77338f3b9a506d5b4d9cef99c`: genuine pure-label
  witnesses, global native sum lower bound, and full harmonic birth.
* LKA36, `particle_log_height_kinetic_action_and_matched_contact_debit.md`,
  `3c68aa2f3b1c8b271671e6c2d0f4f05044bb4c5e`.
* PLP36, `particle_native_plateau_label_weighted_receiver_payment.md`,
  `a0e24bf207cfae93bd19134e40255927b2f4c8f2`.
* IAC36 v2, `particle_inside_action_receiving_conjugate_and_coercivity.md`,
  `bdaaa2c025c1a3592b21c685b8b1f5d78bfa0c79`.

Root identified the usefulness of exact native plateaus before contact
averaging. The finite-atom dual self-budget, complete cutoff/receiver
ledger, and averaging calculation are recorded here. They concern a
label-only optimizer; HFC36's obstruction for arbitrary complete
physical-feature targets is not bypassed or contradicted.
