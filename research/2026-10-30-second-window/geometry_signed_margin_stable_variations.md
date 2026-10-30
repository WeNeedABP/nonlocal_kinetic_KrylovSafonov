# Small full-mark variations preserve the tagged signed source margin

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: proved special sharp-cost stability lemma for the TRC baseline;
independent audit requested. This supplements FME's general likelihood
result. It does not assert sharp-cost transfer from arbitrary reference
laws and does not scalarize the baseline.

The new point is that the TRC baseline has more structure than a small
expected cost: its ACTUAL source measure has a favorable sign and
dominates the raw curvature pathwise. A small row perturbation preserves
that sign. Its sharp estimates can then be proved directly under the
new law, without transferring expectations by Holder.

## SMS1. The retained actual decomposition and its margin

Use the corrected full TRC baseline P_alpha with predictable even row
q_ref in [lambda/2,Lambda+lambda/2]. Retain I, e_I=1-2I, and the actual
continuous-field decomposition

    Y_t=I+e_I U_alpha(t,Z_t)=Y_0+M_t+s_alpha(t)-A_t,
    s_alpha(T)<=C_T alpha^2,
    A continuous, predictable and increasing,
    dA_t>=c dK_t,       c=lambda/4,
    K_t=integral_0^t integral |D_w U_alpha(r,Z_r)|nu(dw)dr. (SMS1)

The domination is a measure inequality on time, retained from TRC's
fixed-annulus supermartingale inequalities and monotone exhaustion.
A may contain an additional singular-in-time increasing component.
No source-density formula for A is assumed. M may have a continuous
martingale part. The initial deficit is EY_0<=C alpha.

The deterministic ancient range and the stable maximal moment bound
give, under every actual law in a fixed enlarged structural interval,

    ||O_T||_2<=C_T alpha,
    O_T=sup_(t<=T)dist(U_alpha(t,Z_t),[0,1]).             (SMS2)

This uses the NEW law's own structural moment estimate. Enlarging the
row interval below changes only fixed constants in that argument.

## SMS2. An equivalent full-mark perturbation and its exact new source

Let h_t(w) be predictable and even. Suppose a positive full-mark
Girsanov likelihood from P_alpha constructs a new actual law Q_alpha
with row q_new=q_ref+h and the same initial joint distribution. A
concrete sufficient condition is FME1: h is bounded, q_new has a fixed
positive lower bound, and integral |h|^2 nu dt has a finite deterministic
bound. Its size need not be uniform in alpha for the cost argument
below; FME supplies the actual equivalence for each chosen law.

Assume the strict amplitude condition

    ||h||_infinity<=2 theta c,       0<=theta<1.        (SMS3)

For fixed theta<1 the row stays in
[(1-theta)lambda/2,Lambda+(1+theta)lambda/2]. For example theta=1/2
permits ||h||<=lambda/4 and gives [lambda/4,Lambda+3lambda/4]. Each
is one fixed structural enlargement with a strictly positive lower bound.

The actual field semimartingale changes by jump covariation. Its
continuous martingale part has zero covariation with the purely jump
likelihood. Since U_alpha is continuous as a function of (t,x,v), its
physical jump is exactly Delta_w U_alpha. Evenness therefore gives
the new tagged field decomposition

    Y=Y_0+M_new+s_alpha-A_new,
    A_new=A-(e_I/2)integral_0^. integral h D_w U_alpha nu dt. (SMS4)

This is a full-mark semimartingale identity, not an arbitrary-row Ito
formula applied to U_alpha. One justification starts with symmetric
finite annuli. For full marks, the likelihood's compensated integrand
is square integrable, and the original field martingale is locally L2,
so their predictable jump covariation exists by Cauchy--Schwarz. The
integral of h D_w U_alpha is absolutely finite because K_T is finite
on baseline paths and equivalence preserves that fact. The two
representations agree by evenness on every annulus and passage.
The signed source added in SMS4 is continuous finite variation.

By SMS1 and SMS3,

    |d(A_new-A)|<=theta c dK<=theta dA,
    (1-theta)dA<=dA_new<=(1+theta)dA,
    dA_new>=(1-theta)c dK.                            (SMS5)

In particular A_new is still continuous predictable increasing. Its
possible singular component was retained, not discarded or estimated
by a nonexistent generator density. M_new is initially a local
martingale under Q_alpha.

## SMS3. Direct NEW-law first and second moment estimates

Apply the initial deficit, SMS2, and the stopped expectation identity
in SMS4. After localization,

    E_Q A_new(T)
       <=E_Q Y_0+s_alpha(T)+E_Q O_T<=C_T alpha.        (SMS6)

To justify removal of localization, first obtain this uniform bound
at bounded localizing stops; monotonicity of A_new and Fatou give its
integrability. The field range envelope makes Y of class D; hence the
existing local decomposition promotes M_new to a true integrable
martingale and permits all bounded stopping times.

Put Z=Y-s_alpha. The same integration by parts used in TRC, now with
A_new and the NEW measure Q_alpha, gives

    E_Q A_new(T)^2/2
        <=E_Q A_new(T)+E_Q[A_new(T)(2O_T+s_alpha(T))].

Use Young's inequality, SMS6, and E_Q O_T^2<=C_T alpha^2, first at
bounded localizations. Absorb a fixed fraction of the square and use
Fatou to obtain

    E_Q A_new(T)^2<=C_T(alpha+alpha^2).                (SMS7)

The original field source under Q_alpha is

    S_new^U=e_I(s_alpha-A_new).

SMS5--7 therefore imply, for fixed theta<1 and alpha<=1,

    E_Q[K_T+K_T^2+TV(S_new^U)+TV(S_new^U)^2]
                                                    <=C_(T,theta)alpha. (SMS8)

The constant does NOT depend on a likelihood upper barrier, its
entropy, its Lp norms, the number of retained jump annuli, or derivatives
of h. Its dependence on theta deteriorates as theta approaches one.
The field/source range bounds promote M_new to a true L2 martingale.
GCV's optional deficits, original unclipped jump-energy inequality,
maximal L2 tag proximity, and fixed-channel receiver bounds consequently
hold with the same O(alpha) order under Q_alpha itself.

The row interval here is the fixed theta-dependent enlarged one stated
after SMS3.
Thus SMS8 is the GCV COST FUNCTIONAL and its same proof on that enlarged
actual-law class, not a claim of literal membership in GCV1's narrower
displayed interval when a perturbation crosses its endpoint.

At the endpoint theta=1, if an actual equivalent change is available
and q_new separately retains a fixed positive lower bound, SMS5 still
gives A_new increasing. SMS6--7, field-source L1/L2, optional deficits,
and receiver budgets therefore remain valid. The raw K domination
and full cost SMS8 are then NOT obtained. This endpoint is useful only
with its separate actual-law/positive-row premise; the generic interval
displayed above has lost its lower bound at theta=1.

## SMS4. Uniform bounded-source families now retain sharp cost

Take h=epsilon D_w phi_g with ||g||<=1. BSP provides a uniform bound
||D_w phi_g||<=C_T and uniform square energy. Choose epsilon so that

    |epsilon| C_T<=2 theta c.

FME constructs actual full-mark changes, uniformly in arbitrary smooth
sources g_alpha of bounded amplitude and arbitrary derivative
complexity. SMS8 then gives the FULL sharp enriched cost uniformly over
that family. Both routes to the common label are available: FME's
two-sided likelihood-integrability passage and ULC's fixed-cost
classifier passage. The latter retains the original logarithmic risk
exponent rather than its Holder-deteriorated version.

This does not contradict FME's general warning or BCL. Those statements
concern arbitrary reference-cost transfer. SMS uses the extra signed
measure inequality dA>=c dK and re-proves all moments under the new law.
The BCL scalar displacement exceeds its favorable drift margin.

## SMS5. Uniform annular variants without a uniform entropy bound

More generally, let h_n be any bounded predictable even perturbations
supported on finite annuli and satisfying SMS3. Each finite-annulus
change is actual and equivalent, and SMS8 is uniform in the annulus
even when its likelihood entropy diverges. Structural tightness and
ULC then preserve the original common label in every limiting physical
law along the common classifier subsequence.

No existence theorem for every arbitrary history-dependent full target
row is inferred. When a particular limiting row can be identified by
the already available smooth-test martingale-problem passage, that
limiting law has it. The readable-label conclusion needs only actual
approximants and their uniform receiver/moment budgets.

## SMS6. Why this local stability does not reach the scalar row

The signed margin can be spent only once. If changes are composed,
their TOTAL correction to A is the integral of the total row change;
one cannot reset c after each equivalent change of law. The sufficient
condition remains a bound on the cumulative adverse source variation.

For TRC's clipped extremal row q_ref=m-a H_clip(e_I DU/d_alpha),
a=Lambda/2, the scalar displacement is

    m-q_ref=a H_clip(e_I DU/d_alpha).

Its maximal amplitude a exceeds the available 2c=lambda/2 unless
Lambda=lambda. More precisely its signed source debit is
(a/2)integral |DU| H_abs, exactly the term already identified in TRC13.
The local margin estimate cannot absorb it in general. Even the equal
coefficient endpoint is critical rather than a strict margin.

Around the baseline, bounded-source residual variation still has the
extra covariance in FME13. SMS8 supplies a richer uniform-cost law
family, but does not remove that term, repair the critical absolute
tail of BSP, or give a nondegenerate scalar Gram for all sources. ENS's
single-source separator applies to this uniform-cost family as well.
The unrestricted target remains unresolved.

Dependencies: corrected TRC
`geometry_tagged_raw_curvature_and_scalar_corrector.md`, blob
`afc999334f3c6f3c8ddb0922259e0e5ea9697632`; corrected GCV
`geometry_global_raw_curvature_value.md`; BSP
`geometry_bounded_source_scalar_potential_limits.md`; FME
`geometry_full_mark_entropy_variations.md`; ULC
`geometry_universal_label_and_fixed_cost_approximation.md`.
