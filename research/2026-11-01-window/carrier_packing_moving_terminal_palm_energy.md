# Fresh-clock Palm reclassification and moving-terminal Hilbert energy

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: independent reconstruction of the local fresh-label comparison,
plus a complete moving-terminal energy lemma. The lemma was independently
reconstructed by `/root/lower_activity` before this writeup. This pays
one specified Palm-prior term, not the remaining full current balance.

Inputs: RSG `lower_activity_retained_subclock_source_gauge.md`, RCI5
`lower_activity_retained_clock_balance_interface.md`, and the exact
fresh categories described there. The original physical law/control is
sampled BEFORE the new categorical seeds are introduced.

## MPE1. What the label comparison actually needs

At every original physical jump with increment w, the disjoint fresh
categories have probabilities

    p_A=a(w)/K(w), p_B=j(w)/K(w),
    p_R=[K(w)-a(w)-j(w)]/K(w).

Assume the deterministic outer channel is dominated by the remaining
REST density pointwise:

    j(w)<=C [K(w)-a(w)-j(w)].                         (MPE1)

The physical path, its control, the A labels, and every other B label
are held fixed when the CURRENT non-A atom is reclassified from B to
REST. Conditional on the complete original unmarked path/control and
all other seeds, the exact B-to-REST probability ratio is p_B/p_R.
Thus this comparison does not change the physical future response.

Given the full original posthistory and the A labels up to the current
time, a past fresh B label (including its q variance mark) has no further
information about the future original path or future fresh seeds. Its
probability depended only on the original prehistory and the already
observed physical mark. Both B and REST make no current A birth, so
reclassification also leaves the current A weight W unchanged. Therefore
the future-birth conditional value after that physical jump is the SAME
value under B or REST, once the current B atom is deleted from the
retained clock and the full physical posthistory is supplied.

This is the essential version statement. It would be false if the
physical control were permitted to depend on these new B seeds, or if
only the physical state rather than its full history were supplied as
an intermediate conditioning variable. The final observation can be
coarser: its comparison is then obtained by conditional Jensen.

At a fixed incoming history, average the resulting REST jump response
over the physical mark law carried by q. The bare incoming prior change
e_q in RCI5 is precisely such a conditional mark/history average. Since
the old density is common and bounded below by the original density,
psi''<=1 gives

    B_H(M0+e_q || M0)
        <=(1/2) integral e_q^2/m0
        <=C E[ |Delta R_s^t|^2 | incoming observation, q ]. (MPE2)

The last expression uses the future-birth Doob value with the current
B atom removed. Fresh-category reclassification and (MPE1) compare its
Palm integral with the expected sum of squares at actual REST jumps,
under that SAME atom-deleted full clock. This is a fresh-seed change
of category followed by Jensen; it is not ordinary compensation of a
future-dependent test.

Past B labels and extra full-clock information beyond t can be retained
for the proof. The former are already known in the full intermediate
history and add no future information there; the latter are independent
of the history through t because the selected B channel has deterministic
Poisson characteristics. Thus a single full-horizon clock can be used
for all s,t below. RSG's full-clock conditional compensator statement
pays this for the infinite retained clock as well as every finite band.

## MPE2. Why a merely bounded potential is insufficient on the diagonal

For ONE fixed terminal t, bounded-supermartingale energy controls

    integral over s of E[sum of jump squares of R_s^t].

It does not automatically control the moving-terminal diagonal t=s+l.
A different bounded terminal random variable can have its martingale
energy concentrated at a different current time. Rectangle integration
and lag averaging are valid consequences, but an arbitrary fixed-lag
bound needs more structure.

The actual future-birth remainder has exactly the required additional
structure: it is an exponential convolution of one bounded adapted
source-rate process. MPE3 uses that structure explicitly.

## MPE3. Hilbert-valued Doob martingale pays every fixed lag

Fix one full retained clock c and its conditional probability law. Let
G_s be the usual filtration containing the full original history, past
A seeds, and the complete retained clock. Let B_u be the bounded adapted
source-rate process on a finite horizon [0,T], with

    |B_u|<=C_B.

For the RCI counting construction one can take

    B_u=(lambda_A/2) W_(u-) 1_E(u,X_u),

with the exact normalization assigned to the finite A channel. Its
predictable A compensator remains unchanged under the full B clock.
The displayed formula is the all-mark acceptance on E. For a
mark-dependent acceptance g(u,Z_(u-),w) in [0,1], use instead

    B_u=(W_(u-)/2) integral a(w)g(u,Z_(u-),w)dw,

and add the bounded rates when several finite A channels are used.
This is still terminal-independent, bounded, and invariant under the
current B/REST relabeling. No acceptance is replaced by the all-mark
one in applying the lemma.
The future-birth remainder is therefore

    R_s^t=E[ integral_s^t h^(-1)e^(-(t-u)/h) B_u du | G_s ].
                                                               (MPE3)

This is an identity for conditional EXPECTED future births, not a
replacement of actual jumps by a deterministic path.

Put H=L2([0,T],du), and regard the full random function B_. as an
H-valued square-integrable terminal variable. Its Hilbert-valued Doob
martingale is

    M_s=E[B_. | G_s].                                  (MPE4)

The separability of H gives a cadlag version with jointly measurable
L2 representatives. For any deterministic s<=t,

    R_s^t=<k_(s,t),M_s>_H,
    k_(s,t)(u)=h^(-1)e^(-(t-u)/h)1_(s<u<=t).            (MPE5)

Along a fixed lag t=s+l, the map s->k_(s,s+l) is continuous in H.
Consequently the jump of this moving-terminal value is EXACTLY

    Delta R_s^(s+l)=<k_(s,s+l),Delta M_s>_H.            (MPE6)

There is no derivative in the terminal time and no unproved diagonal
restriction of a two-parameter energy measure. At a current physical
REST jump, the conditional value on either side is the incoming/postjump
value needed by MPE2; the current mark makes no A birth.

The deterministic kernel norm is

    ||k_(s,s+l)||_H^2=(1-e^(-2l/h))/(2h)
                       <=min(l/h^2,1/(2h))=:c_(l,h). (MPE7)

Cauchy--Schwarz at each jump and Hilbert martingale isometry imply

    E sum_(s<=T-l, REST) |Delta R_s^(s+l)|^2
      <=c_(l,h) E sum_(s<=T) ||Delta M_s||_H^2
      <=c_(l,h) E||M_T-M_0||_H^2
      <=c_(l,h) E||B_.||_H^2
      <=C_B^2 T min(l/h^2,1/(2h)).                   (MPE8)

Continuous martingale energy or jumps of additional observed randomness
only enlarge the middle upper bound. No Markov property of the actual
physical process is used. The constants are uniform in the retained
clock, so integration over c preserves (MPE8).

The construction can be made using finite retained-clock bands first,
or directly under the full-clock disintegration supplied by RSG. Its
energy bound depends only on the bounded driver and horizon, so there
is no small-q counting-rate divergence. A common further observation
only decreases the squared response by conditional Jensen.

## MPE4. Exact paid consequence and remaining scope

Combining MPE1--2 with MPE8 gives the integrated fixed-lag bare-Palm
prior Bregman bound

    integral_s B_Palm(s,s+l) ds
       <=C C_B^2 T min(l/h^2,1/h).                   (MPE9)

This has the O(1/h) size needed in RCI5 and tends to zero as l tends to
zero with h fixed. Its proof uses all four facts: fresh categories
chosen after the original law; a retained channel leaving REST room;
the full-history postjump version identification; and the bounded
source-rate convolution, rather than only bounded future potentials.

MPE9 pays RCI11 under this exact retained-clock convention. It does not
by itself control the actual state/current operators or the off-diagonal
source terms that remain in RCI12. It also does not turn the auxiliary
Gaussian observation into an actual Gaussian endpoint, compare unrelated
conditional priors, or establish the original Holder estimate.

## MPE5. A first-difference response estimate for actual state terms

The same Hilbert bound pays a useful cross term. Let G_s(w) be any
possibly posthistory-dependent response satisfying

    |G_s(w)|<=C_G min(|w|,1)

at actual REST jumps. It may also depend on the retained clock, which
is already in the conditional filtration. The stable upper row gives

    E sum_(REST jumps s<=T) |G_s(Delta V_s)|^2
        <=C C_G^2 T,

because integral min(|w|^2,1) K_s(dw) is bounded. Applying Cauchy--Schwarz
to the ACTUAL jump sum, not compensating a future-dependent integrand,
and then using MPE8 yields

    E sum_(s<=T-l,REST)
              |Delta R_s^(s+l) G_s(Delta V_s)|
       <=C C_B C_G T sqrt(min(l/h^2,1/h)).           (MPE10)

In particular this is O(sqrt(l)/h) at fixed h as l decreases to zero.
Fresh B-to-REST reclassification gives the corresponding Palm estimate
with the constant from MPE1 when its response is a current B atom.

The relevant recent entropy gradient under a common rational-velocity
observation is a concrete example. The observed m,n have uniformly
bounded first and second logarithmic velocity scores, since the
rational kernel has bounded relative derivatives and common Gaussian
convolution preserves those bounds. Hence, for r=n/m,

    |grad_v log(1+r)|+|D_v^2 log(1+r)|<=C_R.

Applying the observation adjoint preserves these derivative bounds.
Its velocity first difference is therefore bounded by
C_R |w| for small w. For large marks, the rational shift moderation
gives the stronger globally useful bound C_R log(1+|w|): both m and n
have shift ratios bounded by a fixed power of 1+|w|, so the shift ratio
of 1+r has the same property. Applying the observation adjoint preserves
this first-difference estimate. The gauge log(1+|w|) has finite squared
integral against the full stable upper row, at both zero and infinity.
Thus the same proof of MPE10 applies with this gauge in place of
min(|w|,1), with a constant independent of h and spatial blur. On a
fixed bounded-jump ball the first derivative alone also suffices.

Thus the term formed by multiplying the recent Doob response Delta R
by a CURRENT physical velocity-test first difference can be passed to
the physical diagonal, uniformly in spatial observation width. This
estimate does not apply to a tilted spatial test without its derivative
bound, does not omit the finite-A postweight increment, and does not
by itself establish the sign or size of the complete state operator.
