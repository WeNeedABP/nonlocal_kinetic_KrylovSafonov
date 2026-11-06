# The native decoder transfer and the exact remaining carrier trace

Date: 2026-11-06. Author: /root/kjn_audit.
Abbreviation: QPD.
Status: proved downstream transfer and explicit missing trace estimate.
This does not assert that the transferred decoder gives overlap.

Inputs read completely:

- [QPS](krylov_actual_core_palm_final_block_comparison.md),
  cce1a32869d96a2932e4f4aefadfd079130d4699;
  [QPE](krylov_actual_core_palm_relative_power.md),
  5e3e8f3ed6232f26a3d231b4d4f3708badeaa260.
- [OEG](../../2026-11-04-window/regularization_upper_core_ordered_envelopes.md),
  071c35ad2341df54ff0f8a12f5eabbf892149953, and its complete audit
  773db4293cc75a30f91356ff98d740dc1dbdb43f.
- [RSE](../../2026-10-30-window/scalar_recent_source_entropy_concentration.md),
  27cfa85826d82e1dcf1447a959f7dddaac580156, and its complete audit
  2b24ed4be907c47d5d548f5c83f850b2096a9011.
- [TSE](../../2026-10-30-second-window/age_transverse_source_linear_escape.md),
  b91e31ae31e83f6eafd7db70bee6a8b3f3575cb4, and its complete audit
  dd75be02b7d30c3cebc55d1c7be16c87b739e90a.

## 1. The suggested native diagonal is allowed for decoder transfer

Write \(\kappa_0=2-\sigma\). Choose fixed
\[
                 a>1/\kappa_0,\qquad
                 r=b^{-a},\qquad h=r^B,
                 \quad B>\sigma+1,
 \tag{QPD1}
\]
and a fixed \(p>1\) in QPE9. Then
\(b r^{\kappa_0}=b^{1-a\kappa_0}\to0\), and OEG's own-law
common spatial decoder has, after its stated native-index and
small-exponent limits,
\[
 \varepsilon_b:=
  \sum_i\int_0^T E_i|A_b(t,X_t)-i|\,dt
                      \le C_T(\log b)^{-1/2}.
 \tag{QPD2}
\]
Use \(A_b\in[0,1]\), allowing clipping if necessary.

Let \(\nu_{i,h}\) be any accepted source cohort of the same bounded
source type as QPS on tag \(i\)'s own actual law. The two rows may
differ. QPE applies to them separately with the same structural
constants. A fixed velocity observation leaves \(A_b(t,x)\) unchanged.
Holder and \(|A_b-i|^{p'}\le|A_b-i|\), where \(p'=p/(p-1)\), give
\[
 \begin{split}
 \int_0^T\int|A_b(t,x)-i|\,d\nu_{i,h}
 &\le
 \left(\int_0^T\int
       \left(\frac{d\overline\nu_{i,h}}
                    {d\overline P_i}\right)^p
                          d\overline P_i\,dt\right)^{1/p}
 \left(\int_0^T E_i|A_b(t,X_t)-i|\,dt\right)^{1/p'} .
 \end{split}
\]
Therefore
\[
 \boxed{\quad
 \sum_i\int_0^T\int|A_b(t,x)-i|\,d\nu_{i,r^B}
            \le C_{T,B,p}(\log b)^{-(p-1)/(2p)}
                  \longrightarrow0 .
       \quad}
 \tag{QPD3}
\]
This transfer is valid. It is not blocked merely because the source
age depends on \(r\). The native index and small exponent can be
chosen after each fixed \(b,r,h\), as OEG requires.

The conclusion concerns the x-only decoder of each source cohort
relative to its own old tagged law. It provides no equality of
the two tagged source base measures, no common spatial support
mass, and no common-row comparison.

### Static initial tag and conservative-reference convention

Equivalently retain a static initial tag \(I\in\{0,1\}\) with any
fixed probabilities \(\pi_i\). Conditional on \(I=i\), use the
corresponding literal OEG law and fresh core/source/proposal noises
independent of the initial tag. The outer feedback and bounded source
weight may depend on \(I\). The observed old and recent measures on
the joint space \((I,t,x,y_v)\) are
\[
  \sum_i\pi_i\delta_i\,dt\,\overline P_{i,t},\qquad
  \sum_i\pi_i\delta_i\,dt\,\overline\nu_{i,h}(t).
\]
Their relative power is the sum of the conditional relative powers
with weights \(\pi_i\), because the same initial-tag factor cancels
in each likelihood ratio. Thus QPE and QPD3 hold on this joint space
with the static tag retained. No conditioning on a terminal or
future-selected label is involved.

The old reference remains the conservative tagged law. If fidelity
is initially known only before an actual stop \(\tau_i\), put
\(e_{{\rm exit},i}=\int_0^T P_i(t\ge\tau_i)dt\). Since the decoder
error is bounded by one, its conservative own-law error is at most
its pre-stop error plus \(e_{{\rm exit},i}\). The corresponding
transferred cohort error is bounded by
\(C(\varepsilon_{{\rm pre},i}+e_{{\rm exit},i})^{1/p'}\).
Source weights can impose the actual stop and remain bounded, so
the upper bound for that cohort is still valid. This does not
replace the denominator by a stopped old law. OEG's expanding-box
exit payment is retained before taking its stated native limits.

## 2. The exact RSE step needs an additional property

RSE's contradiction uses one fixed old phase occupation \(\beta\),
its fixed base \(\tau\), and one bounded Borel affine normal
\(u(t,x)\) satisfying
\[
       u(t,x)\cdot(1,v)=0
               \quad\hbox{for }\beta\hbox{-a.e. phase over a carrier }E.
\]
For every positive age \(h\), exact unobserved phase domination
\(hC_h\le\beta\) then gives
\[
                         M_{C_h}u=0.
 \tag{QPD4}
\]
This is RSE2.3. Its proof next chooses a continuous approximation
\(q\) to \(u\) in the fixed measures \(\tau+\lambda_0\), fixes the
small base set \(\{|q-u|>\zeta\}\), and only then lets \(h\to0\).
The full-rank birth-matrix limit and QPD4 force a fixed amount of
recent mass into that arbitrarily small fixed-\(\tau\) set.
Uniform base relative integrability contradicts this concentration.

QPE gives a uniform relative power for the varying old laws
\(\beta_r\), at \(h=r^B\). It does not give QPD4 for them.
Every literal constant-core law has an absolutely continuous
positive-time phase law; a positive singular limiting carrier
need not be an exact prelimit phase hyperplane. The x-only
decoder in QPD3 is not such a hyperplane constraint: two
disjoint spatial colors do not determine velocity.

This is the first missing hypothesis in the direct RSE substitution,
before any claim about entropy-limit interchange is needed.

## 3. A quantitative version of the TSE carrier step

The size of the missing prelimit error can be displayed explicitly.
Consider bounded incoming and receiving velocities on a fixed
compact base region and continuous normal/center functions \(n,b\).
Let \(E_r\) be a retained base neighborhood of a prospective
limiting carrier. Restrict births to an incoming thin velocity slab
and to fixed marks giving a transverse receiving gap at least
\(\delta_*>0\). Assume the normal/center modulus on the retained
region is small enough on base distances \(O(h)\), as in TSE6.

On the actual good event
\[
             \sup_{0\le u\le h}|V_{s+u}-V_s|
                                  \le\delta_*/4,
\]
a later phase over \(E_r\) must then belong to the bad old phase set
\[
 B_r=\{(t,x,v):(t,x)\in E_r,\
                       |n(t,x)\cdot v-b(t,x)|\ge\delta_*/2\}.
\]
The actual stable upper bound makes the complementary good-event
failure probability at most \(Ch\delta_*^{-\sigma}\).

For transparency use uniform ages in \((0,h)\). QPS/QPE have the
same form for this age law: remove the exponential age tail,
use mean age at most \(h\), and replace the count by the number
of source events in the preceding interval. Its exact Poisson
second moment is at most \(C/h\) after division by \(h^2\).

Write
\[
                         e_r=\beta_r(B_r).
\]
Before any velocity observation, conditional Jensen and Cauchy--Schwarz
with that source-count second moment give
\[
             C_h^r(B_r)\le C\sqrt{e_r/h}.
\]
Therefore the approximate carrier escape bound obtainable by
TSE's actual path argument is
\[
 \boxed{\quad
       N_h^r(E_r)
              \le C\sqrt{e_r/h}
                         +Ch\delta_*^{-\sigma}.
       \quad}
 \tag{QPD5}
\]
For the special telescoping birth weights satisfying the exact
path cap \(hC_h^r\le C\beta_r\), the first term improves to
\(Ce_r/h\). In either version \(e_r=o(h)\) is a sufficient
quantitative prelimit graph condition.

The fixed velocity observation in QPE does not pay this term:
\(B_r\) depends on the original physical velocity. Its old observed
law includes the added observation noise. One cannot substitute
the x-only error QPD2 for \(e_r\), nor recover an unobserved
velocity-event comparison by reversing data processing.

If a fixed limiting carrier is Lebesgue-null, taking that exact
carrier at every \(r\) yields no positive prelimit source, since
the fixed-core laws are spatially absolutely continuous.
One must use neighborhoods \(E_r\). Qualitative weak convergence
and Lusin continuity can give errors tending to zero in iterated
neighborhood/core limits, but they provide no relation
\(e_r=o(r^B)\). RSE and TSE explicitly provide no numerical
modulus for this passage.

## 4. What the very short age sees

The diagonal \(h=r^B\), \(B>\sigma+1\), has
\(h r^{-\sigma}\to0\). With probability tending to one there
is no non-core proposal after the retained source birth in that
short interval. QPS nevertheless uses a longer final block to
smooth the old incoming law; this is the reason its actual
comparison is valid. It does not mean that a fixed positive-age
future of the varying outer row has been compared.

At exactly zero source age, the observed birth measure already
has the simple domination
\[
 \begin{split}
  \overline S_t
    &=\kappa E\int a(t,X_t,V_t,w)g(w)
                     [\delta_{(X_t,V_t+w)}*_vR]\,dw\\
    &\le \kappa a_*A_0\,\overline P_t .
 \end{split}
 \tag{QPD6}
\]
This is just QPS3 and bounded source weights. Its base projection
is dominated by \(\kappa a_*\) times the old base, because a
velocity jump does not move position. It is compatible with any
spatial decoder.

Uniform upper-stable small-time increments and bounded source
velocities also show that recent cohorts at ages tending to zero
converge, against bounded continuous phase/base tests, to their
birth measures. Thus a simultaneous weak limit of QPE's diagonal
can retain precisely the zero-age information in QPD6. The
positive-age carrier escape in QPD5 is extra information.

The conclusion is not that small ages are useless. They do give
the genuine decoder transfer QPD3 and the actual relative powers
QPE10. To turn them into the inherited singular-carrier
contradiction one must additionally prove the quantitative
unobserved graph/escape estimate in QPD5, or provide another
spatial communication argument that uses QPD3 directly.

## 5. The OEG rates at a first-order trace

QPD3 tends to zero, so its transfer is not lost by the logarithmic
native risk. But it has no proved rate of order \(h\):
\[
 h=b^{-aB},\qquad
 (\log b)^{-(p-1)/(2p)}\,h^{-1}\longrightarrow\infty .
 \tag{QPD7}
\]
Accordingly any attempted first-order cohort-current calculation
that divides this particular decoder error by \(h\) is unpaid.
This is a statement about that calculation, not a no-go theorem
for all uses of the transferred decoder.

Errors still proportional to the native exponent \(\alpha\) can
be made \(o(h)\) at each fixed \(b,r,h\). OEG's post-gap ratios
\((1+b r^{2-\sigma})/D_{b,T}\) have already lost that factor and
cannot be reduced in the same way. No source or current identity
has been shown here that avoids both QPD5's graph error and
QPD7's possible first-order cost.

The next executable task is therefore precise: obtain an
unobserved phase carrier error \(e_r=o(r^B)\) for a positive
fixed transverse source, or derive a spatial/binary source
identity in which the valid QPD3 transfer enters without a
division by the shrinking age. Neither statement is included
in the existing OEG, RSE, TSE, QPS, or QPE proofs.

