# One actual population with two endogenous exponential features

Date: 19 November 2026 UTC. Author: `/root/receiving`, following the
one-population simplification proposed by `/root`.
Identifier: **ECF32**, version 1.
Status: actual finite-stage posterior feedback, exact original-row
current gain, and all-order conditional reduction. Endpoint absorption
remains OPEN.

The two features below are evaluated at EVERY particle of one common
phase law. They are not the laws of two immutable tags. This removes
the need for sender-tag conditional densities or a new-law fidelity
theorem. Their opposite-feature product gives the fine face directly.
The source comparison uses the SAME original PDE row for both fields;
it never pretends that this row is the law that was evolved.

## 1. Provenance and exact classical fields

The complete following sources were read:

- NBL31, `../../2026-11-18-late-continuation/notes/native_nonnegative_barrier_exponential_ledger.md`,
  blob `44420c59906d769e7c42df891bcd838bf6ba6009`, for the global
  bounded exponential fields and true box receiver bound;
- BSH28, `../../2026-11-17-evening-continuation/notes/root_bounded_shifted_hinges_exact_reservoir.md`,
  blob `7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3`, which already uses
  two endogenous bounded features on one actual law;
- OBC28, `../../2026-11-17-evening-continuation/notes/receiving_optimized_backprojection_finite_population_tests.md`,
  blob `4ac49a73e5f7ca7e0181b43c849fdb0b28baa7ed`, which already
  writes the exact original-row full-curvature optimization and
  countertests to inferring a favorable current from it alone;
- PFC32 v1.1, `alternative_actual_padded_posterior_feedback_law.md`,
  blob `1564ce77441c9849912e893879daee284b4f9298`, and HTF32,
  blob `8c359688b21e016dd83c601d166f294e15687eb4`, for the positive
  finite-proposal actual-law construction;
- STC32, `alternative_soft_tempered_causal_log_kernel.md`, blob
  `b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`, and the complete
  current/face proof CFE32 with its all-order corollary ACE32.

This note does not claim that endogenous features or curvature
maximization themselves are new. It combines the exact bounded
exponential fields with a realized posterior law, a deterministic
annulus schedule, and the paid causal full-tail current.

At fixed alpha and classical index j, on the original source box
U_j={|x|,|v|<R_j}, retain the original classical equation

    T W_j+L_(k_*) W_j=f_j,   |f_j|<=h_j,
    lambda<=k_*(t,z,w)<=Lambda,
    k_*(t,z,w)=k_*(t,z,-w).                           (ECF1)

The original comparison row need only be the row supplied with the
classical equation. No martingale law for k_* will be assumed.

Use NBL's amplified common smooth barrier B_j on the fixed strip
[0,H_phys], with its decreasing time correction chosen using the
upper row U=Lambda+lambda/2. In particular, for every even row at
most U in the live box,

    (T+L_q)B_j<=0.

Set, with one fixed theta>0,

    F_0=W_j+B_j,   F_1=1-W_j+B_j,
    kappa=theta/alpha,   g_i=exp(-kappa F_i),
    R_B=-(T+L_(k_*))B_j>=0.                          (ECF2)

NBL's deterministic range argument gives, on the COMPLETE original
phase space and at every actual receiver,

    F_i>=B_alpha/2>=0,   0<g_i<=1,
    sup_(z outside U_j, t<=H_phys)g_i<=eta_(alpha,j)->0
                                  at fixed alpha.   (ECF3)

Both smooth fields satisfy the SAME-row comparison

              (T+L_(k_*))F_i<=h_j-R_B.              (ECF4)

There is no folded selector error in ECF4 and no new-law fidelity
assertion. The receiver relation
`F_0'+F_1'=1+2B_j'`, equivalently
`g_0'g_1'=exp[-kappa(1+2B_j')]`, always remains in force.

## 2. One observation family and an explicit output regularizer

Use the actual STC kernel K_r at any 0<sigma<2, fixed soft exponent
0<a0<min(1,sigma), and any fixed m>=0. Its endpoint row is b_r,
its phase Levy measure is M_r, and its exact causal identities give
the favorable own-amplitude term `(m/r)L_(M_r)` and adverse endpoint
`-L_(b_r)`. The full original-row logarithmic clock has a fixed
constant gamma:

              |L_(k_*)^z log K_r(y-z)|<=gamma/r.     (ECF5)

Fix terminal times [T1,T2] inside the physical strip, and a positive
fine floor r_f. Declare ONE age weight for the entire experiment,

    omega_t(r)=r^(-gamma) 1_(r>=r_f)
                                  1_(T1<=t+r<=T2). (ECF6)

Its total weight Omega_t is uniformly finite at these fixed
parameters. The actual row will depend on this declared family but
not on a realized future trajectory or on an individually selected
terminal time.

Let mu_M be the live phase marginal of a candidate probability law
M on phase plus an absorbing true-exit record. Introduce the external
reference R(t,r,y)=K_r*nu_t, where nu_t is the constant-row kinetic
law from a smooth positive polynomial density, as in PFC. It has its
OWN exact equation and the fixed-parameter lower bound
`R>=c(1+|y|^2)^(-N)`. It does not evolve under the real feedback.

For epsilon_o>0 put

    P_i^M=K_r*(g_i mu_M)+(epsilon_o/2)R,
    E_M(t,r)=int Q(P_0^M,P_1^M)dy,
    Q(a,b)=ab/(a+b),   beta_i^M=partial_i Q(P^M).    (ECF7)

Thus 0<=beta_i<=1 and the denominator is everywhere positive. This
is equivalently the quadratic decision problem
`inf_u int K_r[g_0 u^2+g_1(1-u)^2]dmu_M` with the explicit
centered quadratic output penalty supplied by epsilon_o R. Its
total real feature mass is at most two. If E_real denotes the same
risk without the output term, then

              0<=E_M-E_real<=epsilon_o.             (ECF8)

The output regularizer's current and faces will be retained below.

## 3. The full current coefficient and deterministic annulus debt

Freeze the current actual output derivatives while evaluating the
sender and BOTH true original receivers. Define

    c_M(t,z,w)=int omega_t(r) int dy sum_i beta_i^M(t,r,y)
       [K_r(y-z-D0w)g_i(t,z+D0w)
        +K_r(y-z+D0w)g_i(t,z-D0w)
        -2K_r(y-z)g_i(t,z)]dr.                      (ECF9)

Every particle carries both features. There is no conditional
sender-tag measure in ECF9. At a receiver outside U_j its full
bounded original value is still used here; true removal is accounted
for exactly once in the current.

The coefficient is even in w, Borel, and smooth in the original
velocity variables at fixed j. Uniformly over all candidate M,

    |c_M(t,z,w)|<=C Omega_t,
    |c_M(t,z,w)|<=C_(j,alpha,theta,r_f) |w|^2
                   for z in the live box and |w|<=1. (ECF10)

For the second line differentiate the smooth function
`g_i(t,z)int beta_i^M(t,r,y)K_r(y-z)dy` twice in v.
The first two kernel derivative L1 bounds, beta_i<=1, and the fixed
classical derivative bounds on the slightly enlarged source compact
give the constant. No derivative of beta_i in z is being taken.

Let chi_z be smooth, equal to one on the live box and compactly
supported. Let chi_w be smooth and even, equal to one for
2rho<=|w|<=R_mark, zero for |w|<=rho or |w|>=2R_mark, with
0<rho<1<R_mark. Set chi=chi_z chi_w. ECF10 proves, after integration
in physical time and any actual live probability,

    int dt int dmu int (1-chi)|c_M|nu(dw)
            <=C_j rho^(2-sigma)+C Omega_* R_mark^(-sigma), (ECF11)

where constants also retain the fixed physical horizon. At each fixed
j choose rho_j and R_mark,j so that this bound is at most delta_j^ann,
where delta_j^ann->0 is any declared positive sequence. This is a
deterministic choice made from fixed-stage bounds. The ACTUAL physical
law still retains a complete constant stable baseline on every mark.

## 4. An actual common posterior feedback

Write ell=lambda/2, midpoint=(Lambda+lambda)/2, and
`r0(w)=min(|w|^2,1)`. For epsilon_c>0 define

    psi_M=c_M/sqrt(c_M^2+epsilon_c^2 r0(w)^2),
    q_M=ell+(Lambda/2)chi(1+psi_M).                  (ECF12)

On the fully controlled region this is the widened midpoint
maximizer. Everywhere ell<=q_M<=Lambda+lambda/2. It is even in
the original mark and is a single state-only row for the one
population. Both deterministic features enter its common current.

Here is the complete fixed-stage realization. Use the additive full
constant-ell kinetic law, killed at its actual first U_j exit, as a
Borel Markov baseline S. Store the actual time and phase receiver at
that exit in an absorbing record. Superimpose proposals on
rho<|w|<2R_mark at rate

                  Gamma=Lambda nu{rho<|w|<2R_mark},

with that normalized mark distribution and acceptance probability
`chi(1+psi_M)/2`. Accepted proposals use the true shifted receiver
and true box test. Absorbing exit records do not move. The excess
rate is exactly q_M-ell; no inner or outer generator is removed.

The output floor in ECF7 gives a pointwise TV-Lipschitz bound for
beta_i^M with at most a fixed polynomial factor in y. Integrating
against K_r and its translates on the controlled phase/mark compact
gives

          sup_(controlled z,w)|c_M-c_N|<=C_*||M-N||_TV. (ECF13)

All polynomial kernel moments are finite by STC. On the controlled
annulus r0 has a positive lower bound. Therefore the proposal kernel
J_(M,t) satisfies PFC's integrated TV-Lipschitz bound, with a finite
constant at this fixed stage. The positive renewal equation

    M_t=e^(-Gamma(t-t0))S_(t0,t)M_t0
        +int_(t0)^t Gamma e^(-Gamma(t-s))
                          S_(s,t)[M_s J_(M_s,s)]ds   (ECF14)

contracts on short intervals and concatenates over the fixed horizon.
It preserves probability, including its absorbing records.
Interlacing with the resulting deterministic flow M_t gives an ACTUAL
law whose marginals solve ECF14 and hence equal that flow. Its row
uses its own current posterior. The construction needs neither an
original-law density nor uniqueness for a general measurable-row
martingale problem. It is one common Markov family after the fixed
flow has been selected. No limiting common kernel as j varies is
asserted or needed for the inequalities below.

## 5. Exact original-row comparison and positive current gain

Freeze the constructed history. For any real number c and original
coefficient k_* in [lambda,Lambda], the fully controlled selector
obeys

    (midpoint+(Lambda/2)psi-k_*)c
             >=(lambda/2)|c|-(Lambda/2)epsilon_c r0. (ECF15)

This is the original-row comparison: it does NOT replace the given
PDE by an equation under q_M. With chi included and ECF11 used,
the integrated paired current gain satisfies

    (1/2)int dt int mu_t(dz)int (q_M-k_*)c_M nu(dw)
      >=(lambda/4)int dt int mu_t(dz)int chi |c_M|nu(dw)
          -C delta_j^ann-C epsilon_c H_phys.         (ECF16)

The regularization error uses the finite `int r0 nu` and has no
divergent annulus-count factor. Denote the positive term by V_j.
It is gained only AFTER integration over the single age family
ECF6. No separate sign at each age is claimed.

For each feature use ECF4 in its material derivative. The remaining
original-row marked expression is exactly

    K_r' g_i'-K_r g_i+kappa K_r g_i Delta_w F_i
      =K_r g_i[log R_K+Phi(R_K g_i'/g_i)],
    R_K=K_r'/K_r,   Phi(s)=s-1-log s.                (ECF17)

Thus the actual current has a positive reserve

    Res_*(t,r)=int mu_t(dz) sum_i int dy beta_i K_r g_i
       [kappa R_B+int k_*(t,z,w)
                             Phi(R_K g_i'/g_i)nu(dw)]>=0. (ECF18)

This is the original comparison row evaluated on the ACTUAL q_M
occupation and the actual original receivers. It is not an imported
occupation estimate for a law under k_*. Its weights are comparable
to the actual compensator, but no unweighted NBL reserve budget is
automatically transferred. The two receiving features in ECF18 are
the linked deterministic values in ECF2, not independent free choices.

Using ECF5 and Euler homogeneity gives the adverse clock
`-(gamma/r+kappa h_j)E_j`. The causal commutator contributes the
favorable Brier dissipation `(m/r)D_(M_r)E_j` and the exact adverse
endpoint E_b,j of the TOTAL padded populations:

    E_b,j=(1/2)int dy int b_r(w)nu(dw)
          [P(y)+P(y+D0w)][u(y+D0w)-u(y)]^2>=0.       (ECF19)

The reference's endpoint contribution is already included here.
Its remaining physical term is
`(epsilon_o q_ref/2)int(beta_0+beta_1)L_1 R dy`.
The full stable kernel generator has L1 norm at most C/r, so its
absolute value is at most C epsilon_o/r. This is the explicitly
retained external padding current, not a free homogeneous component.

All identities first hold at fixed stage and positive age floor.
The bounded smooth original g_i, their subcritical field growth in
ECF17, STC's complete log estimate, and the finite kernel derivative
norms give the same full-tail passage as CFE/ACE. The positive
reserves are retained by Fatou. No original physical outer mark is
discarded, including those outside the feedback annulus.

## 6. The true faces require no new-law color fidelity

Start the ONE phase law from the declared mixture of the original
two exact anchors. At anchor i the endogenous feature g_i has a
positive lower bound exp(-C theta) after the fixed-alpha classical
limit. Hence the fixed positive-age coarse risk has a positive
lower bound, independent of j and sufficiently small alpha.

At every two original phases, regardless of which particle carried
which initial anchor,

    g_0(t,z)g_1(t,z')
      =exp{(theta/alpha)[W_j(t,z')-W_j(t,z)-1
                                      -B_j(t,z)-B_j(t,z')]}
      <=exp{(theta/alpha)[W_j(t,z')-W_j(t,z)-1]}.      (ECF20)

This holds GLOBALLY, without a good-color restriction. All live
sources lie inside the approximation box. Repeating CFE's explicit
normalized noise cutoff and square-root pair bound gives, for
r_f=alpha^(sigma K),

    limsup_j E_j(T-r_f,r_f)
        <=C_theta alpha^(theta K/4+o(1))+o(alpha^N)
                                                        (ECF21)

after the output padding tends to zero in j. There is no
alpha^(1-eta) fidelity term. The sole input about the evolved law
is that it is the actual live subprobability; the pointwise sharp
modulus and deterministic field product do the work.

Each true box removal costs at most g_0+g_1<=2eta_(alpha,j), by the
bounded Brier derivatives. Diffuse and jump receivers are included.
The external reference is not killed. Both physical time faces are
the exact faces obtained by integrating each characteristic r=T-t;
none is suppressed by changing the row for a different T.

## 7. A permissible order of all parameters

Fix the observer, its gamma, and the terminal strip first. Choose
theta>4 sigma gamma, then ANY fixed K>0 and
r_f=alpha^(sigma K). For each fixed alpha and fixed classical stage
j choose positive epsilon_o,j and epsilon_c,j tending to zero with
j, for example 1/j. Then choose its compact feedback support and
annulus using ECF10--11 so that delta_j^ann->0. Each such stage has
the actual law proved in Section 4; its existence constants may
diverge with j. No uniform TV contraction constant or phase density
is used in taking the following inequalities to the native limit.

At fixed alpha, r_f is fixed. Thus the padding current contributes
at most `C epsilon_o,j r_f^(-gamma-1)`, the selector and annulus
debits vanish by ECF16, and the true box term vanishes by ECF3.
The original residual contributes at most
`C(theta/alpha) h_j r_f^(-gamma)`, which also vanishes FIRST in j.
The output padding face is at most epsilon_o,j r_f^(-gamma).

After those limits, the weighted fine face tends to zero as
alpha->0 by theta>4 sigma gamma and ECF21. There is no intrinsic
alpha^2 selector source, and no native fine floor was chosen after
the j limit. This order is different from merely claiming an
uncontrolled stagewise fine-face limit.

## 8. The one remaining signed gate

Let the weighted current family be exactly ECF6 and its actual
posterior laws be those just constructed. The complete face argument
would give the sharp-profile contradiction if

    liminf_j {
      int_0^(T2) int omega_t(r)
        [Res_*(t,r)+(m/r)D_(M_r)E_j(t,r)-E_b,j(t,r)]dr dt
          + V_j }
                                                >=-o_alpha(1). (ECF22)

Every other source, true receiving, regularization, coarse, fine,
and physical time face has been accounted for above. ECF22 is NOT
proved. In particular OBC already demonstrates that maximizing a
full backprojected curvature does not make its original-row current
nonnegative by itself. The new exact gain must still be compared to
the actual endpoint using the linked endogenous receiving features
and the complete original-row reserve.

The usable advance is an actual common feedback experiment with
globally bounded endogenous exponential features and no fidelity,
gray, raw-exponential, or folded-selector source debt. The remaining
obligation is the single SAME-history signed estimate ECF22, not an
assumed law transfer or a formal maximization over unrealized priors.
