# Old-source bit covariance and the native kinetic variation interface

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **OBV**, version 1.
Status: exact conditional witness and source-scope check. No evolved
native fiber lower bound or spatial derivative trace is proved.

## 1. What the saved singular carrier does and does not exclude

RVP, exact blob `84fecb4a1221fbe7e15d40527bbe12e2fd4581a1`,
Section 4 proves that its genuine evolved product-source population
has no positive ordinary-time subpopulation whose velocity law is
absolutely continuous conditional on the exact (t,X). The proof uses
the null carrier of X+(T-t)V: conditional velocity absolute continuity
would make that pushforward absolutely continuous, a contradiction.

This argument does NOT prove that the conditional velocity is a point
mass, that its covariance vanishes, or that its absolute dispersion is
small. A singular conditional velocity probability may have separated
masses and positive median deviation. Consequently RVP does not exclude
FVC's weaker exact-fiber dispersion premise. Nor does it establish that
premise for an actual native old cohort. Its laws do not carry the saved
same-field, opposite-anchor native failure package.

## 2. The explicit old-bit bounded witness

At an exact (t,x) fiber of an actual tagged occupation, let

    pi_i=P(I=i|t,x),       m_i=E[V|t,x,I=i].

For this paragraph assume the relevant first moments exist. Set

    b_I=(I-pi_1)/max(pi_0,pi_1),
    C_I=E[b_I V|t,x]
        =min(pi_0,pi_1)(m_1-m_0).                    (OBV1)

If one color is absent, take b_I=C_I=0. Otherwise |b_I|<=1 and
E[b_I|t,x]=0. For any common spatial C1 field theta,

    E[b_I(partial_t theta+V.grad_x theta)|t,x]
                           =C_I.grad_x theta.       (OBV2)

Thus its full absolute transport cost is at least
|C_I.grad_x theta|. This is an exact directional witness. In one
dimension a structural |C_I| lower bound would give full spatial
coercivity. In several dimensions one such vector controls only its
own direction; a family of witnesses spanning directions would be
needed for a bound by |grad_x theta|.

There is a version needing NO velocity moment assumption. Fix R<infinity,
let a_R=P(|V|<=R|t,x), and let pi_i^R,m_i^R be the corresponding
conditional color probabilities and velocity means INSIDE that ball.
Set the witness to zero when a_R=0 or a truncated color is absent;
otherwise define

    b_(I,R)=1_(|V|<=R)(I-pi_1^R)/max(pi_0^R,pi_1^R),
    C_(I,R)=E[b_(I,R)V|t,x]
        =a_R min(pi_0^R,pi_1^R)(m_1^R-m_0^R).        (OBV3)

Again its conditional mean is zero and absolute value at most one,
and OBV2 holds with these quantities. This tests a bounded velocity
part of the FULL work; it does not truncate the underlying physical
law or delete its tails.

At the LITERAL product birth, conditional velocity has the same
receiver eta(v) for both old-bit colors. Hence m_0=m_1 whenever
both colors are present, and the analogous truncated means also
agree. The particular old-bit witness OBV1--3 is therefore ZERO
at that face. This does not contradict FVC's positive product-fiber
dispersion: velocity median signs provide different witnesses.
An old-bit witness can become nonzero after evolution, but no
structural lower bound for it is supplied by product birth alone.

## 3. The part actually paid by NKT

NKT, exact blob `67572740022fb34a27c07e033f4f4d6797876b72`,
was read in full at its pinned source. It constructs for the SAME
native Bellman limit F a continuous kinetic BV remainder B^kin
after removing symmetric physical jump sums. On the pre-reward
strip its full variation, and its final-count weighted variation,
are O(d_j). Its actual recent weighting obeys

    E int L_h(t-S) d|B^kin|_t<=C d_j/h.              (OBV4)

Thus every bounded predictable test beta with |beta|<=1 satisfies

    |E int L_h beta dB^kin|<=C d_j/h.                (OBV5)

Measurable versions of the current-fiber witnesses OBV1 or OBV3,
evaluated at incoming states and the immutable bit, are admissible
bounded tests. NKT does not require their conditional mean to be
zero for OBV5. Its count-weighted form remains a statement on the
same path remainder, rather than on a refitted compensator.

NKT explicitly does NOT identify B^kin with
int(partial_t+V.grad_x)F dt. A singular continuous compensator is
retained, and the limit field remains velocity dependent. Therefore
OBV5 cannot simply be rewritten as OBV2 for a spatial decoder theta.

One concrete sufficient additional trace identity would be, for
the SAME occupation and the actual bounded tests under consideration,

    E int psi beta dB^kin
      =int psi(t,x) E[beta V|t,x].grad_x theta(t,x)
                                      m(dt,dx)+error, (OBV6)

where the old field F has been replaced by a common spatial theta,
the conditional centering E[beta|t,x]=0 is preserved, and the error
has a justified native-small bound. The actual recent weight may
also be retained, but then the conditional fiber and centering must
refer to that SAME weighted occupation. A center computed under
the unweighted fiber need not remain centered under recent weighting.

Together with a proved lower covariance witness in the required
direction, OBV6 would turn NKT's paid variation into FVC transport
work. Neither the trace replacement nor the evolved conditional
witness lower bound is established here. Value closeness F≈theta,
joint blurred posterior spread, and RVP's conditional-density
obstruction do not supply either missing statement.

## 4. Exact continuation scope

The next native use of FVC must prove an actual exact-fiber witness
and a same-field variation pairing such as OBV6, or avoid that trace
altogether. It should not state that RVP has ruled out all fiber
dispersion. Conversely the frozen single-graph separation in FVC
does not prove a failure of fiber dispersion for the native old
sources. No such propagation or failure theorem is claimed here.

Exact related source: FVC
`51672f7ed7c6f88610ddb4c0b660290f45356397`.
Root requested this check of RVP against FVC and an explicit
old-bit/NKT witness. The formulas and source-scope distinctions
above are the resulting conditional interface, not a target resolution.
