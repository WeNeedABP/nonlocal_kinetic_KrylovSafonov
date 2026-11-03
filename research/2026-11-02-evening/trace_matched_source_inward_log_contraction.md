# A matched finite source gives strict near-inward logarithmic contraction

Date: 3 November 2026. Author: `/root/trace_geometry`.
Status: auxiliary coupling estimate; independent audit requested.

This improves NIP's complete near-inward first-hit cost by allowing
one actual paired finite source. At the classical realization stage
each marginal retains its original kernel field; in the relaxed
limit the original continuous profile and admissible predictable
even marginal rows are retained. It does not supply a complete contracting cycle from a
pure-velocity or outgoing sharp contact.

## MSI1. Statement and the preserved marginal rows

There is one position and one velocity, with transport `X_i'=V_i`.
Let `D=X_1-X_0`, `W=V_1-V_0`, and `k=1+sigma`, `0<sigma<2`.
The two marginal original predictable rows have the same full stable
lower and upper bounds. Start at

    D_0=d>0,       W_0=-v<0,       epsilon=d/v^k.

Use the actual coupling below for a short initial interval, then
full marginal rows with joint jumps supported on the two coordinate
axes. Let `tau` be the first
spatial meeting. There are structural positive constants
`epsilon_0,alpha_0,c,C` such that, for
`epsilon<=epsilon_0`, `0<alpha<=alpha_0`,

    E |W_tau|^alpha
      <=v^alpha {1+C alpha epsilon
          -c epsilon[1-exp(C alpha)epsilon^(alpha/k)]}.       (MSI1)

After possibly decreasing those two small constants, this implies

    E |W_tau|^alpha
      <=v^alpha {1-c epsilon min(alpha log(1/epsilon),1)}.    (MSI2)

All constants retain the original ellipticity ratio. The hit is
complete, finite almost surely, and uses the genuine postjump law.
This is a coupling of admissible original marginal processes. It is
not an assertion that an arbitrary previously fixed pair of path
laws already carries this joint coupling in its old filtration.
MSI7 explains its realization for the original sharp-profile laws.

Normalize by kinetic scaling to `D_0=epsilon`, `W_0=-1`. Fix a
structural ball radius `B=2` and choose

    J(w)=j_0 1_(|w|<B),
    0<j_0<=lambda/(2 B^(1+sigma)),       q=2B j_0.

Before one common source event, each marginal residual row is
`K_i-J`. Its lower bound is at least half the original lower bound.
The residual driving channels are independent at the constructive
approximation stage; the resulting joint residual jump measure is
supported on the coordinate axes. There is
one common rate-q source clock, active only until `H=epsilon/4` or
its first event. At that event both marginals make a uniform ball
mark, coupled as in MSI2 below. After that event, or after H if no
event occurred, use the full marginal rows with those separate driving
channels. The relative jump row is consequently the sum of two even
rows; no independence of entire history-dependent future laws is needed.

Thus at every time EACH marginal's complete row is its original
K_i: residual `K_i-J` plus rate-q uniform marks before the event,
and K_i afterwards. The full original small jumps and tails remain.
The relative row need not be even at the common source event; none
of the proof applies an even-row theorem across that event without
accounting for it separately.

## MSI2. The exact source coupling and its success probability

Given the two prevelocities v_0,v_1, let I_i=[v_i-B,v_i+B]. Couple
the two UNIFORM POSTvelocity laws maximally. More explicitly, put

    c(y)=(2B)^(-1)1_(I_0 intersect I_1)(y),
    p=int c(y)dy=(1-|v_1-v_0|/(2B))_+,
    r_i(y)=(2B)^(-1)1_(I_i)(y)-c(y).

The joint postvelocity measure is

    c(y)dy delta_y(dy') + r_0(y)dy r_1(y')dy'/(1-p),          (MSI3)

where the second term is zero when p=1. Its marginals are exactly
uniform on I_i, so both physical increments remain centered and
even. On the diagonal component the new relative velocity is ZERO.
The joint kernel is weakly continuous in the two prevelocities:
interval indicators and overlaps are continuous in L1, and the
residual product has total mass 1-p when that denominator tends to
zero. This also gives a measurable chronological construction.

Let T be the common first-source time, and define

    zeta=inf{t>=0: |W_t+1|>=1/2 before the common source},
    theta=T wedge zeta wedge H.

Equivalently zeta is the first exit for the independent residual
motion stopped at T; a simultaneous residual and source jump has
probability zero. Until theta, `-3/2<W<-1/2`, so

    5epsilon/8<=D_theta<=epsilon.                              (MSI4)

In particular the spatial hit cannot precede theta. Define G as
the event that `T<H`, no residual exit precedes T, and the common
source uses the diagonal part of MSI3. On its pre-source strip,

    P(match | prehistory)>=1-3/(4B)>=1/2.

The stopped residual maximal estimate and source compensator give

    P(T>t, zeta>t)>=1-Ct,        0<=t<=H,
    P(G)>= (q/2)int_0^H P(T>t,zeta>t)dt >=c epsilon.            (MSI5)

This uses the ACTUAL predictable source intensity. It does not
subtract an O(epsilon) noise probability from an O(epsilon) source
probability; integrating the good predictable flag loses only
O(epsilon^2). On G, `W_theta=0` and MSI4 still holds because X is
continuous at the common source.

## MSI3. The true residual exit and a bounded-delay continuation

Fix an FPM exponent `0<beta<min(1,sigma)`. Its conditional constants
are valid for the residual and original lower/upper bounds here.
For the bad residual-exit event `B_ex={zeta<T wedge H}`, the usual
upper maximal tail, including the actual overshoot, gives

    P(B_ex)<=C epsilon,
    E 1_Bex [1+|W_theta|^beta]<=C epsilon,
    E 1_Bex [1+R_theta^beta]<=C epsilon,
    R_theta=|D_theta|^(1/k)+|W_theta|.                         (MSI6)

The residual jump martingale can simply be stopped at T for this
upper estimate; its even upper characteristics suffice. Integrating
the tail from 1/2 to infinity gives the beta estimate, since beta<sigma.

If a residual exit occurs before the common source, a common event
may still remain. Do NOT apply FPM directly across that event.
Instead continue until H, unless the spatial hit happens first.
On this bounded remaining interval there is at most one additional
source jump of relative size at most 2B. The residual upper estimate
and `D'=W` give conditionally

    E [sup_(theta<=r<=H)|W_r|^beta+R_H^beta | F_theta]
                                  <=C(1+R_theta^beta).        (MSI7)

At H the full joint jump measure is supported on the coordinate axes,
so the relative row is the sum of two full even marginal rows. Apply FPM there on the event
that the first hit has not yet happened; use the displayed supremum
on its complement. Thus

    E[|W_tau|^beta | F_theta]<=C(1+R_theta^beta)                (MSI8)

on B_ex. This is the only bounded-delay repair needed for the
possibly still unborn common event. It also proves eventual hitting
and sufficient moments for every continued residual exit.

On an unmatched source event before zeta,H, the common event has
already occurred, the postvelocity is bounded by `3/2+2B`, and
FPM applies immediately to that full even-relative-row continuation.
This event has probability at most qH=O(epsilon). On G, FPM gives
the sharper SCALE-sensitive estimate

    E[|W_tau|^alpha | F_theta]
           <=C_F^(alpha/beta) D_theta^(alpha/k)
           <=exp(C alpha)epsilon^(alpha/k).                 (MSI9)

No relative-velocity gap is divided by in this step.

## MSI4. The complete short-flight comparison has an alpha factor

Choose a fixed smooth even capped logarithm ell such that

    ell(w)=log|w| for |w|>=1/4,     ell(0)=0,
    inf ell> -infinity,

with bounded first and second derivatives. Put
`F_alpha(w)=exp(alpha ell(w))`. Then
`F_alpha(-1)=F_alpha(0)=1`, and it agrees with `|w|^alpha`
throughout the good velocity strip. Restrict `alpha<=beta/2`.

NIP3's full-tail estimate gives `|L_res F_alpha|<=C alpha`
at every departure in that strip. The common source has bounded
relative marks, hence its complete finite jump contribution is
also O(alpha), uniformly in the coupling outcome. Stopped Dynkin
therefore gives, with the TRUE postevent value at theta,

    E F_alpha(W_theta)<=1+C alpha epsilon.                    (MSI10)

The upper stable beta moment pays the full overshoot and the
localization of this polynomial-growth test; no bad endpoint is
discarded.

On `{theta=H}` there has been no residual exit or common event.
The relative state is still inward, with speed between 1/2 and 3/2
and gap at most epsilon. NIP's complete even-relative-row first-hit
bound therefore differs above `F_alpha(W_theta)` by at most
`C alpha epsilon`.

On B_ex, conditional Jensen applied to MSI8 and the capped-log
subtraction used in NIP4 give

    E[|W_tau|^alpha | F_theta]-F_alpha(W_theta)
                       <=C alpha(1+R_theta^beta).             (MSI11)

On the unmatched source event the same difference is O(alpha),
because its postradius is bounded. Integrating these two costs
uses MSI6 and the O(epsilon) source-event probability. On G the
subtraction is instead the FAVORABLE quantity

    exp(C alpha)epsilon^(alpha/k)-1.

Choose epsilon_0 small enough that this is nonpositive for every
allowed alpha. Combining MSI5 and MSI9--11 proves MSI1. Every source,
residual-exit, no-source and later no-hit face is included.

## MSI5. Strict logarithmic gain

Let `L=log(1/epsilon)`. Decrease epsilon_0 until `L/k-C>=L/(2k)`.
Then

    1-exp(C alpha)epsilon^(alpha/k)
       >=1-exp[-alpha L/(2k)]
       >=c_k min(alpha L,1).

For alpha L<=1, choose epsilon_0 still smaller so that the negative
`c epsilon alpha L` term dominates `C alpha epsilon`. For alpha L>1,
choose alpha_0 small enough that `C alpha epsilon` is at most half
the fixed `c epsilon` gain. These choices are structural and prove
MSI2 in both ranges. No first-order expansion of an unknown hitting
distribution has been used.

## MSI6. Scaling, true finite windows and the scope of the gain

Restoring velocity scale v means using a ball channel of radius Bv,
rate q v^(-sigma), and duration `epsilon v^sigma/4`. Each channel
still lies below half the original lower row; the actual physical
increments have their original even marginal laws. The match
probability remains c epsilon. Scaling proves the displayed theorem.

The relative process has a full even row after the deterministic short
interval. Its FPM maximal beta and hitting-time beta/sigma moments,
combined with the paid initial bounded interval, remove genuine
no-hit faces at a finite terminal time exactly as in NIP5. Therefore
an original profile martingale comparison may be made on finite
windows before that limit, without asserting an artificial stable
continuation is an original-profile martingale.

The contraction requires a strictly positive INWARD spatial gap.
Its gain tends to zero as epsilon tends to zero. A pure-velocity
contact has zero spatial gap and immediately starts on the outgoing
side; an outgoing return has a separate positive logarithmic cost.
MSI2 neither pays that cost nor selects an inward sharp contact.
In particular, continuity of a sharp alpha-profile alone does not
transfer this vanishing gain to its zero-gap contact. A global
Holder estimate does not follow from this near-inward block.

## MSI7. Actual sharp-profile realization and provenance

For a prescribed finite-adaptive classical MRP approximation, the
construction is literal: remove J from each fixed lower baseline,
run the remaining independent baseline/adaptive proposals, add the
one common finite rate-q channel with kernel MSI3, then restore the
independent J channels after its event or deterministic expiration.
Each coordinate has exactly its previous marginal generator. Thus
each smooth original profile has the same martingale/source equation
in the JOINT past filtration. No anticipatory conditioning is used.

The MRP relaxed-law limit can be taken jointly for the two paths,
their two control measures and the finite source flag, including
its match-component mark. The common
channel kernel MSI3 is weakly continuous, finite and bounded in
increment; its rate and deterministic expiration are fixed in this
construction. It therefore passes with its marked poststate and
diagonal-match component. The remaining controls have the same
compact weak-star bounds as MRP4. Their joint generator has residual
jumps only on the two coordinate axes, before and after expiration.
This property passes through the joint martingale problem; no
simultaneous residual jump is added. Small-jump continuous cross
covariance cannot appear, because each coordinate's uniform
second-moment rate below radius r is O(r^(2-sigma)). The relative
process away from the one common event therefore has precisely the
sum of the two predictable even marginal rows required by FPM/NIP.
Independence of the complete limiting future path laws is neither
asserted nor required.

Marginal original-profile
martingales pass by MRP3--5's compact containment, local uniform
approximation and uniform square integrability. This supplies an
admissible ORIGINAL continuous-profile realization of the coupling,
not a coupling assertion for unrelated already-selected laws. As in
MRP itself, the limiting rows are admissible predictable barycenters;
they are not identified with a previously prescribed Borel kernel
field. Exact preservation of a coordinate's kernel field is claimed
at the classical approximation stage only.

The quantitative proof itself uses only the stated actual joint
characteristics, NIP's complete inward estimate, and FPM's conditional
small-power hitting theorem. NIP is
`trace_complete_fast_inward_passage.md`,
`d13b495b3a2ba7c363a1b4df7fe12872bd1bb115`; FPM is
`trace_uniform_scalar_first_passage_moments.md`,
`8d8ed2e85857faf6f2289a7b5880daeb467aba7a`. The original profile
realization is `../../sharp_profile_relaxed_martingale_realization_20261027a.md`.
These files were read for the present derivation. The finite ball
channel and true receiver accounting agree with BVT; this theorem
uses an actual paired source and does not condition on a successful
future pattern or delete unsuccessful source faces.
