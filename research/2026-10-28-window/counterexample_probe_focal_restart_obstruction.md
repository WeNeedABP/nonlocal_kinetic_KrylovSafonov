# Multiple singular focal times and the unpaid all-time construction

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: new auxiliary two-focus construction, buffered arbitrary
chronological focus construction, and exact all-time obstruction;
independent audit requested. No counterexample to the
classical Holder target or to spacetime occupation overlap is claimed.

Inputs read in full:
`entropy_approximation_kinetic_endpoint_segregation.md` (KES), including
its actual real-increment lift and common-Haar entrance laws; the
antecedent was independently reconstructed in
`counterexample_probe_nonkinetic_segregation_input_audit.md`.
`label_rigidity_kes_preterminal_density.md` (KPD), frozen
`bac3f28fb2bf60e03106447e04b040a702f38573`, already proves and separately
audits smooth strictly positive spatial densities before one focus.
The preterminal density proof is NOT duplicated here.

## FRC1. A small additional entropy consequence of KPD

KPD gives, for the explicit KES laws with focus T,

    p_i(t,x)<=C/(T-t),       0<=t<T,
    int p_i(t,x)dx=1.

Therefore

    int_0^T int p_i log^+p_i dxdt
          <=int_0^T log^+(C/(T-t))dt <infinity.        (FRC1.1)

The bound uses the mass identity before integrating time; integrating
the crude density upper bound itself would diverge and is not the
argument. Thus this particular singular-endpoint construction even
has finite positive spatial occupation entropy. It has a common
positive spatial component on every compact preterminal spacetime
box by the stronger, already audited KPD statement.

## FRC2. The first focal law retains conditional velocity density

Use KPD's sampling notation. First sample the complete unshifted
nonkinetic path Y with initial representative r in [0,P). Sample
v_0 independently with smooth compactly supported density g, then
sample the integer N with probabilities

    P(N=n | r,Y,v_0)=P h(r+nP-Tv_0).

Let A=tau(T) and let I_T be the finite terminal stochastic integral
of (T-t)^(-1)dY_(tau(t)) from KES3. It depends only on Y. Exactly,

    X_T=Y_A+NP,           V_T=v_0+I_T.

For any nonnegative Borel F,

    E F(X_T,V_T)
      =E_Y sum_n int P h(r+nP-Tv_0)g(v_0)
                    F(Y_A+nP,v_0+I_T)dv_0.          (FRC2.1)

In particular the regular conditional distribution of V_T given X_T
is absolutely continuous for Law(X_T)-almost every X_T. One precise
proof is to integrate a set whose velocity fibers are Lebesgue-null
for Law(X_T)-almost every x. Formula (FRC2.1) vanishes on every good
fiber after the translation v=v_0+I_T. Bad x have zero X_T mass, so
their total contribution also vanishes. Thus the joint measure is
absolutely continuous with respect to Law(X_T) tensor Lebesgue_v.

Consequently, for every deterministic delta!=0,

    Y_0^delta=X_T+delta V_T

has an absolutely continuous real distribution: condition first on
X_T and use the nondegenerate affine image of its conditional velocity
density. No density for X_T itself is required; it is in fact singular.

## FRC3. Reweighting the common-Haar entrance laws

The audited KES antecedent supplies two actual nonkinetic laws Q_i,
with the same periodic coefficient khat, initial representative
uniform on [0,P), and disjoint periodic null occupation carriers C_i.
Disintegrate Q_i over its initial representative. After deleting one
Haar-null set, these conditional laws satisfy the martingale identities
for a countable determining family of smooth tests, rational time
intervals and bounded past cylinders. Hence they may be integrated
against ANY initial probability absolutely continuous with respect
to Haar. Martingale extension gives all usual tests afterward.

For a real absolutely continuous initial point, use its representative
modulo P and translate the conditional real path by the corresponding
integer multiple of P. Periodicity preserves the common generator.
An additional initial variable, here the initial velocity, may have
an arbitrary conditional distribution given that point: sample the
new nonkinetic future conditionally independently of that additional
variable given the initial point. The martingale identities remain
valid in the enlarged filtration by conditional expectation.

There is a universal full-measure set G of operational times u>0 such
that BOTH Q_i(Y_u in C_i)=1. At every u in G, disintegration shows this
same assertion for Haar-almost every initial representative. Thus it
remains true for every absolutely continuous reweighting, even when
that reweighting depends on u. This observation removes a possible
circularity between the next time offset and its initial projection.

## FRC4. Exact two-focus proposition

Fix any first focus T_1>0, the structural data of KES, and its two
common-product-initial kinetic laws up to T_1. For almost every
delta>0 there is a continuation to T_2=T_1+delta, under ONE common
piecewise Borel kinetic coefficient with the same stable bounds and
increment symmetry, such that the two spatial laws are mutually
singular at BOTH T_1 and T_2.

To prove this, set

    Y_0=X_(T_1)+delta V_(T_1),
    A_delta=delta^(sigma+1)/(sigma+1).

Under each tag the first variable has a real density by FRC2. Use
FRC3 to start the common nonkinetic coefficient khat from this exact
initial Y_0, retaining the original joint law with V_(T_1). On the
second interval use c(t)=T_2-t and the KES deterministic clock

    u(t)=int_(T_1)^t (T_2-s)^sigma ds.

The converse KES transformation starts EXACTLY from the existing
phase point because Y_0-delta V_(T_1)=X_(T_1), and gives the common
second-stage coefficient

    k(t,x,v,w)=khat(x+(T_2-t)v,(T_2-t)w).

All characteristics, zero truncation drift, finite terminal velocity
and literal dX=Vdt follow from the audited pathwise KES construction;
the initial velocity need only be finite almost surely, not bounded.
Concatenation at a deterministic time preserves the martingale problem
by conditioning on the full first-stage past. Neither a strong Markov
selection nor conditioning on future jumps is used.

The strictly increasing C1 map delta -> A_delta sends the complement
of the full-measure good-time set G back to a Lebesgue-null set on
every compact subinterval of (0,infinity). For all other delta,
X_(T_2)=Y_(A_delta) belongs to C_i under tag i. The first-stage carrier
statement is unchanged. This proves the proposition. The second
time is not asserted to be an arbitrary prescribed time.

## FRC5. Why this does not iterate for free

There is a universal algebraic obstruction to retaining KPD's smooth
independent velocity reserve after a singular focus. Suppose X lies
almost surely in a Lebesgue-null Borel set A and put Y=X+delta V,
delta!=0. Disintegration of the identity X=Y-delta V gives

    Law(V | Y=y) is carried by {v:y-delta v in A}

for Law(Y)-almost every y. This carrier is Lebesgue-null. Thus the
conditional velocity law given the NEW focal coordinate is necessarily
SINGULAR, even when Y has an ordinary density, as it does in FRC2.

The second-stage entrance law is therefore started with a singular
conditional velocity distribution. Its future nonkinetic coordinate
can be sampled given Y, but no independent smooth initial velocity
integration remains to prove that V_(T_2) conditional on X_(T_2) has
a density. That was the exact input allowing FRC2 to produce an AC
initial projection for the next stage. Neither stable upper/lower jump
bounds nor the existing nonkinetic occupation theorem establishes it.

The next executable obligation for this architecture is to prove, or
disprove by an actual-law construction, that some choice of the second
entrance kernels restores enough transverse absolute continuity that
X_(T_2)+delta_3 V_(T_2) is absolutely continuous for a usable next offset.
Without that result the argument supplies two foci, not an arbitrary
finite list WITHOUT intervening smoothing, a dense set, or an all-time
spatial classifier. The free-buffer construction below bypasses this
particular direct-restart obstruction; it does not supply the missing
all-time classifier.

## FRC6. Dense times and moving increment bands

For one focus, a nonkinetic increment band |z|~1/m becomes the physical
velocity band |w|~1/[m(T-t)]. Hence the envelope moves in physical time.
A deterministic time-dependent logarithmic-envelope theorem may cover
such a coefficient, but a theorem requiring one fixed increment mask
does not apply merely by relabeling its radii.

More generally, if a candidate uses Z=X+c(t)V, cancellation of transport
requires c'(t)=-1 almost everywhere between restarts. Keeping c small
through a long interval therefore requires repeated resets of c.
At a reset the focal coordinate changes by Delta c times V, and the
entrance law and its conditional velocity distribution must be paid
again; the original singular carrier is not automatically preserved.

Even successfully producing singular laws at a countable dense set of
times would not itself yield singular spacetime occupation. Such a
time set has measure zero, and the singular spatial carriers are Borel
sets with no closed-set continuity principle that would propagate
membership to every time. An all-time label requires actual physical-
time occupation control, or an independently justified limiting
construction retaining fixed carrier marginals on sets of positive
time measure. Neither is established here.

## FRC7. A positive free interval restores full phase density

This extension was suggested by `/root`. Fix a constant stable multiplier
a_0 in [lambda,Lambda]. The free kinetic process over a positive interval
has an increment vector in (X,V) with characteristic function

    exp[-c_sigma a_0 int_0^s |eta+r xi|^sigma dr].

For fixed s>0, norm equivalence on the finite-dimensional unit sphere
gives

    int_0^s |eta+r xi|^sigma dr
       >=c_s (|xi|^2+|eta|^2)^(sigma/2).

The integral is strictly positive for every nonzero pair because a
nonzero affine function cannot vanish almost everywhere in r. Thus the
characteristic function and all its polynomial multiples are integrable.
Fourier inversion gives a bounded smooth phase density.

This density is strictly positive everywhere. First, the free phase law
has full support: two nonzero velocity jumps in two disjoint small time
windows can reach an arbitrarily prescribed phase neighborhood because
the map from their two marks to the final position and velocity has
nonzero determinant when their times differ. Suppress all other jumps
above a small cutoff, and use the small-jump second-moment estimate to
keep the remaining path in an arbitrarily small tube with positive
probability. Marks and times can be slightly perturbed to avoid zero
marks without losing the target neighborhood. This proves full support
for every positive interval. Its continuous density is positive on an
open dense set. Now split the interval into two equal pieces. In the
kinetic convolution formula, the two open dense positivity sets, one
translated and transported by the invertible ballistic linear map,
have nonempty open intersection for every target phase point. The
convolution is therefore strictly positive at that point.

Starting from ANY phase probability, convolution with this kernel after
the ballistic initial transport gives a bounded smooth strictly positive
phase density. No initial moment or density is required. The process
still has multiplier a_0 and exactly the original stable bounds.

## FRC8. Focal lift from an arbitrary positive phase density

Suppose the phase at the start of a focal pulse has density rho(x,v).
For pulse length delta, the initial focal coordinate is Y_0=X+delta V.
The transformed pair (Y_0,V) has density rho(y-delta v,v). In particular
its first marginal nu(y) is absolutely continuous, and the conditional
velocity distribution has density

    q(y,v)=rho(y-delta v,v)/nu(y)

for nu-almost every y. If rho is strictly positive, q is positive
Lebesgue-almost everywhere in v for nu-almost every y.

Sample the actual nonkinetic entrance future from FRC3 conditionally
independently of V given Y_0. If I_t denotes its clocked increment
integral, then before the focus

    X_t=Y_(u(t))-c(t)[V+I_t],       c(t)>0.

Conditional on the entire nonkinetic path, V retains density q(Y_0,.).
Hence X_t has a density at every preterminal time, equivalent to Lebesgue
measure whenever rho was strictly positive. At the focus,

    X_T=Y_A,           V_T=V+I_T.

The same fiber argument as FRC2 shows that V_T conditional on X_T is
absolutely continuous. These statements require only conditional
independence of the newly sampled future given Y_0; they do not presume
an independent velocity before conditioning on Y_0.

## FRC9. Arbitrary prescribed chronological foci, with buffers

Let 0<T_1<...<T_N be ANY prescribed finite increasing list. Start the two
tags from the same phase probability, which may be the same smooth compact
product used in KES. Use the SAME periodic nonkinetic coefficient khat
and disjoint periodic carriers C_i from FRC3 for every focal pulse.

For each j choose a pulse length delta_j strictly smaller than
T_j-T_(j-1), with T_0=0, and with A_(delta_j) in the universal good-time
set G. Such choices exist in every open length interval because G has
full measure. Run a common free stable coefficient on
(T_(j-1),T_j-delta_j), then the common focal coefficient

    khat(x+(T_j-t)v,(T_j-t)w)

on (T_j-delta_j,T_j). The free part has positive length, so FRC7 restores
a strictly positive full-phase density under each tag. FRC8 and FRC3
then produce the exact actual focal continuation with X_(T_j) in C_i.
The resulting coefficient is one deterministic piecewise Borel function
of (t,x,v,w), shared by both laws, with unchanged ellipticity/evenness.
Each branch law may choose its own nonkinetic entrance selection; a
common Markov selection is neither assumed nor needed.

The same construction works for a countable strictly increasing sequence
T_j tending to a finite T_infinity. Before T_infinity only finitely many
stage boundaries occur on each compact subinterval, so conditional
concatenation defines an actual law there. Uniform stable upper bounds
give finite expected total count of jumps larger than one, and a finite
expected total quadratic variation for the compensated jumps of size
at most one, over [0,T_infinity). Thus V has a finite almost sure limit
at T_infinity; X extends by its time integral. Bounded smooth-test
generator estimates pass martingale identities to that endpoint. The
coefficient may be assigned any admissible value at the single endpoint.
No carrier assertion at T_infinity follows just from those at T_j.

Every NON-FOCUS time belongs to a positive free interval or to the
preterminal part of a pulse started with positive phase density. By
FRC7--FRC8 both spatial laws at such a time are equivalent to Lebesgue
measure. The exceptional focus times are countable. Fubini therefore
shows that the two full spatial spacetime occupation measures are each
equivalent to dt dx on (0,T_infinity) times R. In particular they overlap
on every positive-volume spacetime set. These many singular endpoints
still provide NO immutable spatial label on a positive-time set.

The construction cannot simply prescribe a countable dense set of focus
times inside an interval: a strictly increasing chronological sequence
has at most its final accumulation point, and a positive buffer between
every consecutive prescribed focus cannot accommodate an order-dense
schedule. Hierarchical insertion would change the incoming phase laws
of later pulses; a limit would additionally need to preserve actual
generator identities AND positive-time carrier occupations. Neither
follows from the endpoint construction.
