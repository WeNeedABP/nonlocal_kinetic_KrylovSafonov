# A row-weighted bit-risk identity and the mixed amplitude gap

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **RQB**, version 1.
Status: exact positive one-channel identity and same-input Hilbert-space
inequality. The full marked native current is not identified with a
single amplitude derivative. Independent audit requested.

The coefficient information potential in a frozen estimate can be large
even when a binary label is fixed. A more appropriate potential for a
mixed-label test is the coefficient-weighted prediction error itself.
It is bounded by the SAME bit risk. Its exact derivative exposes both
the density cross term and the full-mark diagonal that remain to be paid.

## 1. A single actual symmetric translation channel

Let L be a conservative symmetric translation-invariant jump generator
on the output space, first with a finite even jump measure. Its full
square form is

    Gamma_L(f,g)=L(fg)-f Lg-g Lf,
    Gamma_L f=Gamma_L(f,f).                           (RQB1)

Start with a joint latent law of a location, a bit I in {0,1}, and a
bounded positive coefficient q, lambda<=q<=Lambda. The coefficient is
held fixed as a latent variable during the following auxiliary blur.
Apply the SAME independent semigroup exp(aL) to the output location
for all its moments. Write their output densities as

    p_a, n_a=p_a u_a, v_a=p_a E[q|O_a],
    w_a=p_a E[Iq|O_a],
    m_a=w_a-u_a v_a=p_a Cov(I,q|O_a).                 (RQB2)

Assume p_a>0 on the observed support. An initial positive smooth
observation kernel suffices. Each of p,n,v,w obeys partial_a f=Lf.
The unweighted posterior is u=n/p. The exact quotient identity is

    partial_a u=L u+Gamma_L(p,u)/p.                  (RQB3)

The coefficient-weighted bit risk uses THIS posterior, not a refitted
q-weighted posterior:

    J_q(a)=E[q(I-u_a(O_a))^2]
          =int [(1-2u_a)w_a+u_a^2 v_a],
    lambda R_I(a)<=J_q(a)<=Lambda R_I(a),
    R_I(a)=E[(I-u_a(O_a))^2].                        (RQB4)

These inequalities hold for arbitrary correlations of the latent bit,
coefficient, and location. In particular the potential is paid by bit
uncertainty, rather than by the uncolored mass alone.

## 2. The complete reverse physical current of this channel

At the displayed frozen observation, the original forward physical
channel with parent coefficient q has moment derivatives

    partial_t p=L v,      partial_t n=L w.           (RQB5)

This is the complete source-coefficient jump channel: q is evaluated
at the original parent, and convolution commutes with the common
translation channel. No receiving coefficient is substituted.
Differentiating the Brier risk and using symmetry of L gives

    partial_t R_I
       =int[(1-2u)Lw+u^2 Lv]
       =-2 int m Lu+int v Gamma_Lu.

Thus its full reverse current is

    C_q(a)=2 int m Lu-int v Gamma_Lu.                (RQB6)

The final nonnegative form is retained. RQB6 is not merely the
covariance part of the physical current.

## 3. Exact differentiation of the row-weighted bit risk

Since int w_a is constant under the auxiliary channel,

    partial_a J_q
       =-2 int m partial_a u
                       +int[-2u Lw+u^2 Lv].

Apply symmetry and L(u^2)=2u Lu+Gamma_Lu. Combining this calculation
with RQB3 and RQB6 yields the exact identity

    partial_a J_q
       =-2 C_q-int v Gamma_Lu
                       -2 int (m/p)Gamma_L(p,u),

    C_q
       =-(1/2)partial_a J_q-(1/2)int v Gamma_Lu
                       -int (m/p)Gamma_L(p,u).       (RQB7)

The density cross term is part of the identity. It is not removed
by the coefficient bounds or by observing that J_q<=Lambda R_I.
For a finite channel all displayed integrals are legitimate for
bounded u,q and integrable p: |m|<=C p, and the L1 difference bounds
control the cross term. Infinite-activity passages require the actual
complete square/cross integrability and compensated limits; they are
not asserted for a general prior without those hypotheses.

No amplitude-dependent terminal ground, finite-output integration
weight, or varying latent coefficient is included in RQB7. Introducing
one creates its own exact derivative or integration-by-parts terms.
In particular applying RQB7 to IRA is a further task, not a silent
identification already supplied by this lemma.

## 4. A positive flat-density consequence and its exact scope

If the uncolored output density is constant and L preserves constants,
the density cross term vanishes. On a normalized torus, for example,
uniform p remains uniform under the common auxiliary semigroup. Then

    int_(a_0)^(a_1) C_q(a)da
      = [J_q(a_0)-J_q(a_1)]/2
                       -(1/2)int_(a_0)^(a_1)int v Gamma_Lu da
      <=(Lambda/2) R_I(a_0).                         (RQB8)

The common jump channel may be the full constant stable generator
provided the positive-age expressions are justified by their full
cutoff passage. In that case the physical row is a single scalar
factor q of the latent state multiplying the SAME mark measure.
This is a valid full-current bound for that restricted channel and
flat uncolored prior. It is not a theorem for arbitrary marked rows.

## 5. The real full-mark diagonal

For the original stable problem the frozen coefficient is q_w, and
the physical generator is a continuous sum of individual even
translation channels L_w. RQB7 can be applied separately to a q_w
only if the auxiliary differentiation is along that SAME L_w.

If a common stable amplitude has generator L=sum_w L_w, then
partial_a J_(q_w) differentiates ALL those channels. It is not the
individual derivative partial_(a_w) J_(q_w) required to reproduce
C_(q_w,L_w). Nor may infinitely many copies of the bound
J_(q_w)<=Lambda R_I be integrated against the infinite stable mark
measure without a proved compensated weight or telescoping identity.

Consequently RQB8 does not contradict the full-mark FBW calibration,
which chooses q_w differently on different mark scales. It identifies
a useful risk-bounded potential and the exact missing diagonal
aggregation. The density term in RQB7 is a second, independent
obligation outside the flat case.

## 6. A same-input mixed amplitude inequality

There is also a general positive matrix fact which does not require
flat density. Let T_0,T_1 be conditional-expectation operators from the
SAME normalized latent prior to two observations, with the second
obtained by further independent noise from the first. Thus T_1=S T_0
for a contraction S between the corresponding output L2 spaces.
On the latent Hilbert space put

    A=T_0^*T_0-T_1^*T_1.                             (RQB9)

Then A is a positive contraction. For any bit I and bounded q, define
Delta_I=<I,AI>, Delta_q=<q,Aq>. Cauchy--Schwarz for A^(1/2) gives

    |<I,Aq>|<=sqrt(Delta_I Delta_q)
                          <=||q||_infinity sqrt(Delta_I). (RQB10)

For a bit, Delta_I=R_I(observation 1)-R_I(observation 0)>=0.
Thus this mixed gap is governed by the increment of the SAME bit
risk. The q used at the two ends of a comparison must be the same
latent function. Priors and q may vary between separate comparisons
provided the norm and risk assumptions are kept for each one.

If a family indexed by z has int_(z_0)^M Delta_I(z)dz<=C, then

    int_(z_0)^M |<I,A_z q_z>|dz
                 <=||q||_infinity sqrt(C(M-z_0)),
    int_(z_0)^M |<I,A_z q_z>| dz/z
                 <=||q||_infinity sqrt(C/z_0).       (RQB11)

The same statement holds after an additional finite horizon average,
with its total measure included in Cauchy--Schwarz. A native fine
budget for the larger-noise bit risk is a sufficient premise for
the Delta_I integral, when that exact larger-noise experiment has
actually been checked. The premise is not inferred for a changed
population, terminal weight, or a different classifier.

RQB10--11 concern a mixed amplitude GAP. They do not identify the
marked physical current with that gap, remove the density term in
RQB7, or prove the required full-mark aggregation. In particular the
unweighted O(sqrt(M)) prefix estimate is not itself a closing
coefficient-one logarithmic current estimate.

Exact contextual bindings: FBW
`5c201694490c359eebfbe4ebd98be1bd29e94fdd`;
BSD v2 `77382dd366bbab325daa8a41653d4be9c10a3098`;
original RKR `bab46f6afa2c623590d1bcb012530cd2bbad71a4`.
These are scope comparisons; the one-channel and Hilbert-space
proofs above are self-contained.

Provenance: the row-weighted bit-risk potential and exact density-cross
identity were derived here while testing /root/covariance_gate's
mixed-label amplitude route. /root supplied RQB9--11's same-input
positive-contraction argument and requested its inclusion. No native
marked-current closure or authoritative target resolution is claimed.
