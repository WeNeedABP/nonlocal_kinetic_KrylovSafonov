# BHC36 — Balanced Hellinger current and an exact height/information ledger

21 November 2026. Author: `/root/contact_current`. Version 2.
**Actual-law auxiliary theorem; independent audit requested.**
The unrestricted Hölder target is not resolved. This note extends the
full-row DHC36 calculation to the balanced homogeneous Hellinger overlap,
and keeps the exact transport, copy, source, receiver, and exit terms.
It also identifies precisely which parts survive an output-velocity-indexed
family of actual terminal potentials. It supplies no lower bound for the
mass of a selected common receiving channel.

## 1. One fixed physical diagonal and actual augmented laws

Fix a terminal time T, put h=T-t, and first restrict to a positive-age
compact band h>=h_*>0. For each colour i=0,1 let mu_i be its finite actual
path/history measure, of raw mass m_i>0. Its phase Z_t=(X_t,V_t) has
X'=V and the complete predictable physical row

    k_i(t,omega,w)=k_i(t,omega,-w),
    lambda<=k_i<=Lambda,
    nu(dw)=|w|^(-d-sigma)dw.                              (B1)

Every joint receiving mark includes its TRUE post-jump height and any
latent history. The two rows need not be the same function of history.
All uses of native height geometry require that it was constructed on
these particular laws; B1 alone is not that construction.

Allow a jointly measurable family of nonnegative finite càdlàg adapted
heights U_i^u(t), indexed by a fixed velocity parameter u in R^d. For
almost every u assume the actual complete source decomposition

    dU_i^u <= [A-S_i^u(t)]dt+dM_i^u,
    S_i^u>=0,                                           (B2)

with the original decreasing compensator and every vertical martingale
and jump retained. Localize on integrable initial components if needed.
The parameter u is fixed while taking the physical-time decomposition.
It is not an independently resampled receiver or observation age.

The ordinary case is U_i^u=U_i, independent of u. The intended extension
is U_i^u=H_i+eta P_i^u on the SAME probability space, where P_i^u is an
actual terminal receiving potential. Its construction, joint measurable
versions, conditional finiteness, and any terminal/entrance faces remain
inputs. In particular, a family of slab potentials cannot be silently
concatenated without its upward resets.

Let K_h be the same positive hard-cap CBF32 density for both colours,
with its fixed structural amplitude and cap. Its exact identity is

    partial_h K_h(y-z)
       -(y_v-v).grad_(y_x)K_h(y-z)=B_h K_h(y-z),          (B3)

where B_h is the VERTICAL, translation-invariant symmetric generator
with measure b(h,w)nu(dw). It is not CBF's different age generator A_h.

Choose a decreasing convex g with 0<g<=1 and define

    q_i(t,y)=int g(U_i^(y_v)(t))K_h(y-Z_t)dmu_i,
    e(t,y)=sqrt(q_0 q_1),        E(t)=int e(t,y)dy,
    beta_i(y)=(1/2)sqrt(q_(1-i)(y)/q_i(y)).               (B4)

For finite heights and positive K, q_i>0 and E>0. Always
E<=sqrt(m_0m_1). At each output the two Euler masses are EXACTLY balanced:

    beta_0 q_0=beta_1 q_1=e/2.                           (B5)

The family may depend on y_v but not y_x. That restriction is important:
the output transport y_v.grad_(y_x) can then be integrated without
differentiating a potential in its parameter. A general y_x-dependent
height would create another actual transport term, absent from this note.

## 2. Two probability bridges on the original noise bases

At the fixed time in question write

    M_i(domega,dy)=m_i^(-1)K_h(y-Z_t(omega))dmu_i(omega)dy,
    P_i(domega,dy)=E^(-1)g(U_i^(y_v))K_h(y-Z_t)
                      sqrt(q_(1-i)/q_i)dmu_i(omega)dy.    (B6)

Both are probabilities. Under M_i the added noise is exactly the original
independent K_h sample, regardless of whether the potential depends on
the sample's velocity coordinate. P_i is only an algebraic bridge used
to integrate the current. No P_i dynamics, changed physical row, or
derivative of P_i is asserted. Both P_i have the SAME output marginal

    pi(dy)=e(y)dy/E.                                    (B7)

Set ell_i=-log g(U_i^(y_v))>=0 and

    L_0=log(m_0m_1/E^2)>=0,        L=1+L_0.              (B8)

Then the following exact identity holds with finite terms:

    KL(P_0||M_0)+KL(P_1||M_1)
       +E_(P_0)ell_0+E_(P_1)ell_1=L_0.                 (B9)

Indeed

    log(dP_i/dM_i)=log(m_i/E)-ell_i
                         +(1/2)log(q_(1-i)/q_i).

The last two output-log-ratio integrals cancel because of B7.
Here are direct finiteness checks, so that cancellation is legitimate.
Using g^2<=g and then int q_(1-i)<=m_(1-i),

    int (dP_i/dM_i)^2 dM_i
       <=m_i m_(1-i)/E^2=exp(L_0).                     (B10)

Thus each relative entropy is finite. Conditional Cauchy--Schwarz under
the actual raw kernel gives

    E_(P_i) exp(ell_i/2)
       <=sqrt(m_i m_(1-i))/E=exp(L_0/2).                (B11)

For example int sqrt(g)K dmu_i<=sqrt(q_i q_i^raw), and
int sqrt(q_(1-i)q_i^raw)<=sqrt(m_i m_(1-i)). Finally
sqrt(ab)|log(a/b)|<=C(a+b) makes the output-log-ratio integrals finite.
This proves B9 without any moment assumption on the original height.

The exact balance in B9 is stronger than applying two unrelated entropy
bounds: height information and both changes of measure spend the SAME
log-overlap budget. It uses only 0<g<=1. It does not require g to be
independent of y, nor any derivative of the output-dependent potential.

## 3. Original receiving current and the precise copy term

Freeze beta_i at the current q. At source (omega,y), abbreviate

    U=U_i^(y_v)(t-),       K=K_h(y-Z_(t-)),
    U'=the TRUE post-physical-jump U_i^(y_v)(t),
    K'=K_h(y-Z_(t-)-(0,w)).

The complete original receiving remainder is

    C_i(omega,y,w,U')
       =g(U')K'-g(U)K-g'(U)K(U'-U).                    (B12)

It is integrated against the full actual joint post-height kernel
Q_i(dU'|omega,w), the original k_i nu(dw), dmu_i, and beta_i(y)dy.
The original row is not first reduced by a common-receiver channel.
Evenness is used only in the paired original-row principal value.

Define the raw copy contribution

    C_copy=sum_i int beta_i(y)
             int g(U_i^(y_v)) B_h K_h(y-Z_t)dmu_i dy.    (B13)

At every finite localization the exact physical-time formula is

    dE = {sum_i int beta_i g'(U_i)K a_i dmu_i dy
               +C_phys-C_copy}dt+dV+true signed faces,  (B14)

Here a_i is the declared PRE-COMPENSATOR drift in the actual decomposition
`dU_i=a_i dt+dM_i-dC_i`, with C_i nondecreasing. Its absolutely continuous
part is still in C_i; it has NOT also been subtracted from a_i. C_phys is
the full B12 integral. The diffuse part of dV contains the negative-
height-compensator tangent, complete continuous quadratic variation of
U_i, and the expected convex remainders of pure vertical jumps. These
are favorable because g is decreasing and convex.

At an atomic purely vertical or decreasing-height source face, first
combine the actual conditional height tangent and convex remainder into
the nonnegative output-density increment. The contribution to dV is then
the EXACT nonnegative Hellinger secant along that increment, with its
varying first variation. It is not the old beta_i multiplied by that
increment. This convention is the singular-source counterpart of the
diffuse product rule and applies also to an initial disclosure atom.
If the source is given only by B2, use the resulting lower measure inequality

    dE >= {-A sum_i int beta_i b_g(U_i)g(U_i)K
             +sum_i int beta_i b_g(U_i)g(U_i)K S_i
             +C_phys-C_copy}dt+dV+true signed faces,
    b_g=-g'/g.                                          (B15)

The equality B14 is an exact localized semimartingale product identity,
not an equality inferred from a source upper bound. Singular favorable
defects in a subsequent bounded-coordinate passage are retained in dV.

To check the kinetic sign, physical transport of K is
-v.grad_(y_x)K, while the diagonal h=T-t contributes -partial_h K.
By B3 their sum is

    -y_v.grad_(y_x)K-B_hK.

The first term becomes -y_v.grad_(y_x)q_i because U_i^(y_v) is independent
of y_x. Euler homogeneity makes its overlap integral
-int y_v.grad_(y_x)e=0. This can be justified by the exact measure-
preserving output transport flow, or first with bounded velocity and
then with spatial cutoffs growing faster than the velocity cutoff.
No first moment of an unrestricted velocity prior is being assumed.

If U_i is output-independent, q_i is a genuine convolution and B13
has the more informative exact sign and square formula

    C_copy=I_B>=0,
    I_B=(1/2) int dy int b(h,w)nu(dw) e(y)
       [sqrt(q_0(y+(0,w))/q_0(y))
          -sqrt(q_1(y+(0,w))/q_1(y))]^2.                 (B16)

Subtract e(y+(0,w))-e(y) from the Euler jump variation and integrate y
to obtain B16. All row normalizations are those of B_h in B3.

For an output-velocity-dependent height, B16 is in general FALSE:
B_h also moves the output parameter of g. Only the raw term B13 is
in the true physical identity. No sign is claimed for it in that case.
This is the exact distinction needed for fixed-centre terminal potentials.

## 4. The unbounded first variation and limiting convention

One convenient finite analytic regularization is

    Phi_delta(a,b)=sqrt((a+delta b)(b+delta a)), 0<delta<=1.

Its two partial derivatives are nonnegative and bounded. It is only a
regularization of the scalar overlap; original particles, native labels,
rows, and receiving histories are not relabelled. Its current is linear
in each original coloured density. For purposes of an entropy estimate,
one may algebraically represent the two arguments by positive mixtures
of the original measures, with the original colour still retained as a
latent coordinate. That representation does not license a native mixed
colour comparison before delta tends to zero.

Phi_delta tends pointwise to sqrt(ab). Its derivatives obey

    partial_i Phi_delta(a,b)<=2 beta_i(a,b)+sqrt(delta),  (B17)

as follows directly from the formula for the derivative. The exact
finite identities can therefore be proved on bounded height, phase,
mark, and output localizations. The estimates in Sections 5--6 give
integrable negative parts on a positive-age compact band. Negative
parts, copy, and the adverse A-source pass by domination; nonnegative
receiver excess, source S, and vertical terms pass by Fatou. This yields
the B15 lower measure inequality with every stated favorable reserve.
It does not discard an uncontrolled negative defect.

For clarity, on one conservative compact time interval with finite
càdlàg heights and paths, E has a positive lower bound, possibly depending
on the actual law. Choose a positive-mass component on which the path
and height suprema are bounded for each colour. Strict positivity of
K_h on compact h and output sets then bounds E from below. Thus the
entropy bounds below are locally integrable in physical time. For an
output-indexed family the analogous statement requires a positive raw
mass/output subset with a joint bounded-height component; alternatively
localize directly on regions where E is bounded below. No structural
positive lower bound for E is claimed by this argument.

Where all signed current terms are integrable, B14 itself passes as an
equality. The auxiliary lower bound below needs only the stated lower
measure interpretation. True birth/exit faces are handled separately
in Section 8 and are never absorbed into a limiting defect.

## 5. DHC height and own-noise moments on the balanced bridges

Now take the exact DHC36 weight

    T(u)=int_u^infinity exp[-exp(r)]dr,
    g(U)=T(1+epsilon U)/T(1),
    Q=exp(1+epsilon U),
    b_g(U)=epsilon kappa(Q),       Q<=kappa(Q)<=Q+1.      (B18)

It is decreasing and convex, as is sqrt(g). DHC gives

    Q<=C(1+ell),        b_g<=C epsilon(1+ell).           (B19)

By B9, for each 0<a<=1,

    sum_i E_(P_i) Q_i^a<=C_a L^a,
    sum_i E_(P_i) b_g(U_i)<=C epsilon L.                 (B20)

Let Z_noise be the normalized K_h noise. HLS/HHD and the bounded-jump
Chernoff estimate give two own-noise envelopes, with structural constants:

    F(Z)=1+|Z|log(2+|Z|),
    S(Z)=1+log(2+|Z|),
    E_(M_i) exp(cF)<=C,
    E_(M_i) exp[exp(S/C)]<=C.                           (B21)

These are bounds under the raw independent-noise base M_i, so they remain
true even when the bridge weight is output-dependent. The entropy
inequality and B9 yield

    sum_i E_(P_i) F<=C L,
    sum_i E_(P_i) S^j<=C_j[1+log(1+L)]^j,  j>0.         (B22)

For the second estimate first apply entropy to exp(S/C), obtaining a
bound C L for its bridge mean. The global concave majorant of
(log z)^j then gives the displayed logarithmic moment. This replaces
the bounded-Euler-weight argument in DHC; beta_i itself is unbounded.

The exact raw copy bound, also in the indexed-family case, is therefore

    |C_copy|<=C E L/h.                                  (B23)

Indeed B3, kinetic scaling, and the logarithmic score estimate give
|B_hK_h|/K_h<=C F(Z_noise)/h, and each colour's Euler mass is E/2.
The adverse physical A-source in B15 is separately bounded by

    A sum_i int beta_i b_g gK<=C epsilon A E L.          (B24)

The constants in B23 and in the original receiving estimate below are
independent of epsilon. Its physical source dependence remains explicit.

## 6. Full original negative cost, with all true receivers

For every source-output pair and actual receiver, put a(w)=log(K'/K).
DHC's exact conjugate gives

    C_i>=g(U)K f_U(a(w)),
    f_U(a)=inf_(Y>=0){exp(a)g(Y)/g(U)-1+b_g(U)(Y-U)}.    (B25)

The difference is a NONNEGATIVE actual receiver excess. Its receiving Y
is the true U' in B12; it is not selected as a function of the artificial
output by a new dynamics. In particular same-receiver Jensen excesses
such as SRJ36 can be retained if the potential is output-independent.
For an indexed family the true U'^u is different for different parameters,
so that additional same-Y assertion requires its own justification.

Fix max(1,sigma)<r<2. HHD supplies the lower log-kernel remainder

    a(w)>=zeta.w-C h^(-r/sigma)|w|^r,
    h^(1/sigma)|zeta|<=C S(Z_noise).                    (B26)

DHC's full even-row calculation, using the original k_i, is

    PV int f_U(a(w))k_i(w)nu(dw)
       >=-(C/h){Q^(1-sigma)log Q S^sigma
                       +Q^(1-sigma/r)log Q}.           (B27)

It uses only the upper row bound and retains all receiving tails. Its
explicit paired negative majorant is integrable before any positive
threshold remainder is passed by Fatou. Multiply by beta_i gK and use
B20--B22 with Holder exactly on the SAME bridges. One obtains

    C_phys >= -(C/h)E L^theta + R_true,
    theta=1-sigma/(2r)<1,       R_true>=0.               (B28)

Here R_true includes the actual receiver excess of B25; it may retain
additional nonnegative scalar-conjugate remainders. To verify the only
mixed moment, take

    a_*=(1-sigma)_+ +min(sigma,1)/4<1,
    gamma=(1-a_*)/2.

Then Q^(1-sigma)log Q<=C Q^a_*. Holder with exponents
1/(1-gamma),1/gamma uses the height power
2a_*/(1+a_*)<1 and the finite noise moment sigma/gamma. It gives
L^a_*[1+log(1+L)]^sigma, bounded by C L^theta. The curvature term uses
Q^(1-sigma/r)log Q<=C Q^theta. Thus no independence of height and
observation is introduced in B28.

Combining the exact balances yields the useful conservative-strip
lower inequality

    dE >=[-C epsilon A E L-(C/h)E L^theta-C_copy]dt
             +P_source dt+R_true dt+dV,
    P_source=(E/2)sum_i E_(P_i)[b_g(U_i)S_i].            (B29)

For an output-independent height, C_copy=I_B in B16. For an indexed
family use B13, with B23 as an available upper bound. No original
lower-ellipticity gain has yet been proved by B28 alone.

## 7. Full native receiving source and what balance does not give

Suppose a genuine source completion provides, on each fixed output
velocity parameter u=y_v,

    S_i^u=eta j_i^u(V_i)w_i
                    int rho^u(v') E[Y_i'|omega,v',u]dv', (B30)

where the SAME rho^u is used for both colours, j_i^u rho^u is a true
physical subchannel, and w_i is the actual declared sending weight.
Y_i' can be either the original receiving height as in TRP36 or the
completed receiving height as in SRP36, according to the proved source.
Those are different formulae; B30 never interchanges them.

At fixed y let p_i^y be the true g-weighted posterior on histories,
so dP_i=pi(dy)dp_i^y. Define the two actual source measures

    dnu_i^y=(eta e(y)/2)b_g(U_i^(y_v))j_i^(y_v)(V_i)
                                     w_i dp_i^y.       (B31)

For any coupling Pi_y whose marginals are dominated by nu_0^y,nu_1^y,
couple the actual receiving heights at the common v'. If the compatible
native receiving trace gives

    Y_0'+Y_1'>=L_native(X_0,X_1),                       (B32)

then the positive source in B29 obeys

    P_source >=int dy int L_native(X_0,X_1)dPi_y.       (B33)

This is the full native bound, with no subtraction of sending heights.
It follows directly from the two actual receiving marginals, not by
minimizing a pair of unrelated heights. All receivers must be legal for
B32, and all actual subchannel and source multiplicities are retained.

The Hellinger Euler masses e/2 are balanced BEFORE channel selection.
After selection their masses are

    (eta e/2) E_(p_i^y)[b_g(U_i)j_i w_i].                (B34)

They need not be equal, and their common dominated mass is not supplied
by E/2. A natural-scale channel can lose factors from distant actual
velocities relative to its fixed common centre. B9 controls certain
posterior moments, but does not create a pointwise lower rate in B34.
This is the precise outstanding source-coupling obligation.

## 8. Actual births, exits, and terminal-potential faces

If a true finite-time face changes the two output densities from q^- to
q^+, its contribution is the exact secant

    Delta E=int [sqrt(q_0^+q_1^+)-sqrt(q_0^-q_1^-)]dy.   (B35)

For absolutely continuous source/removal measures the corresponding
first variations are beta_i times their actual output currents. For
atomic faces use B35, not a derivative at an unrelated density. An
ordinary positive birth gives a nonnegative secant. A true exit can give
a negative one. Hard exit mass alone does not bound this loss because
beta_i is unbounded. A common removal hazard bounded by c gives the
standard lower loss -cE by homogeneity; that is a different hypothesis.

An artificial upward reset of a terminal potential is likewise a real
negative face for this construction, although it is not a physical jump
of the original height. TRP36's reset and exponential-resolvent faces
remain exactly present. SRP36's self-completion leaves its own terminal
and entrance costs. Neither source is a free global improvement.

If a velocity-indexed potential is proved on one fixed full terminal
interval, with no reset, then B29 applies directly on that interval and
uses its actual B2 source. The mere existence of separate fixed-slab
potentials does not establish that premise.

## 9. Supported consequence and exact open point

The balanced overlap has a complete actual physical-time current. Its
unbounded Euler derivatives are paid by the exact B9 bridge ledger,
not by truncating away rare outputs. The DHC full-row negative cost and
the hard-cap raw copy envelope retain the same sublinear/linear powers
of log inverse risk as for Brier, with constants independent of epsilon.
The common native source can be paired through the balanced Euler
carrier, but every rate, sending-height factor, receiver law, and true
face remains visible in B31--B35.

A closure still requires a quantitative original-row or completed-source
gain that pays enough of the actual C_copy on these same carriers. The
native observation-noise cap in DHC36 still applies. Neither balanced
tangent masses nor the entropy identity alone supplies that gain.

## Exact sources and provenance

- CBF32: `../../2026-11-19-morning-continuation/notes/root_nonstable_causal_birth_observer.md`,
  blob `5a96f340370216b76984fd1ae61193d06bb373ba`.
- HSP35 v2: `../../2026-11-20-duality-contact/notes/original_singular_height_superposition_and_optional_trace_v2.md`,
  blob `fe42198eb3ab21c7ab8715666a791b6ec58385e8`, audit
  `4b7feb677d0406be381122d05ae460d3480e22d3`.
- DHC36: `particle_double_exponential_height_conjugate_and_noise_cap.md`,
  blob `a2bf61c777c231a1b5c5f92b8d54f568c185e086`, independent audit
  `../audits/current_audit_double_exponential_height_conjugate.md`,
  blob `df59e3823658458ec4c20679d2920fcecbcc605b`.
- HHD36: `particle_hardcap_hessian_decay_and_holder_score.md`,
  blob `6c2c71442085f65e08840812a61c60ee935cc464`, direct audit
  `3f0015fa819dc5cfb58f058dd3e896d74970be8d`.
- HSC27: `../../2026-11-17-morning-continuation/notes/root_hellinger_geometric_score_and_coefficient_potential.md`,
  blob `74dc261aae2f3241feed7219812d251b64e96b85`, especially its exact
  warning that hard exits are not bounded by their unweighted mass.
- The Gaussian centered-score result
  `../../2026-11-20-duality-regularisation/notes/duality_hellinger_centered_score_no_log.md`,
  blob `b4f1effbab70812ee7018ccef8cd7cf6eda44092`, was reread; no Gaussian
  covariance identity or coefficient heat payment is imported here.
- TRP36: `direct_terminal_receiver_potential_and_full_native_source.md`,
  initial frozen blob `bb6df3f053cb3d9be4ff3d50714353ed6560762c`.
  The source formula B30 is conditional on the precise proved version;
  any later review correction must be reconciled before application.
- SRP36: `direct_self_completed_receiver_potential.md`, announced frozen
  blob `0638f5934b923b33478074f03b1ebc28b6d226e1`. Only its declared B30
  interface is used, not an unaudited additional conclusion.

Version 1 is preserved as
`../versions/current_balanced_hellinger_physical_current_and_height_ledger_v1.md`,
blob `36d56d0cfcb04517bee2f14d2ddb11d382bf7fd4`. During independent review,
`/root/direct_proof` requested the explicit atomic source-secant convention
and the pre-compensator drift convention in Section 3. Version 2 makes
those two bookkeeping conventions explicit; the scalar, bridge, kinetic,
and current estimates are unchanged.

The bridge ledger was derived here before TRP's balanced-source question.
`/root` suggested the output-velocity-indexed terminal-potential interface
and stressed the loss of the convolution copy square. `/root/direct_proof`
owns the actual future-potential constructions. These are proof inputs,
not independent audits of this note.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
