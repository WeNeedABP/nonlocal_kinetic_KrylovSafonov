# Reconstruction audit: even refreshed risk and its native faces

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.

Frozen source: `notes/even_refreshed_risk_native_faces_and_transport_ledger.md`
(ERN), blob `925e0cfa0a573dad110e80a968e440b4c627c9c2`.

Verdict: **NO_GAP_FOUND in ERN's auxiliary ledger, native faces, and
explicitly conditional closing scope.**

I read the entire source and reconstructed the measure equations and
both faces. I authored RPT, audited SRK, and independently derived the
paired-risk consequence and the kernel domination used in ERN12.
Those conceptual contributions are disclosed in the source. This is
a fresh check of the frozen derivation, not a claim of independent
discovery of every component.

## 1. Complete relative collision control and L1 legality

SRK's starting-variable estimate for the reflected kernel, together
with the product estimate, bounds `|L_q^v K|` by a structural multiple
of the half-sum `K`. The factor of two is absorbed into the constant,
not into a new source reservation. In the receiving variable both
terms are translated copies of the same natural Student, so their
full absolute centered generators are separately bounded by their
own kernels. These are the two different operator orientations
required in ERN4--5.

The transport flux uses the incoming velocity `v`. Its total variation
is at most `int |v| kappa(v) M`, which is bounded by the finite cohort
mass because `d+sigma>1`. This holds even when the receiving natural
Student has no first moment. Testing the actual common kinetic law
against the gain gives exactly the negative spatial divergence plus
the signed starting-collision production in ERN7.

After the positive copy, the divergence is L1 by the spatial kernel
derivative, the signed production is relatively bounded, and the
whole copy derivative is L1 by ASC with the FAST observation Student.
Thus both L1 derivatives in ERN8 are legitimate at every stable order.
They do not separately integrate an unbounded receiving-velocity
transport flux.

The signs in ERN10 follow directly from these two derivatives. The
bounded squared-loss first variation and Euler's homogeneous identity
convert each relative colored-measure bound into a constant times
the OWN risk `R`. The reference Dirichlet term is nonnegative and has
the stated upper bound by the full centered natural-kernel estimate.
The remaining combined action is precisely ERN9. No full-row negative
source square has been counted twice or silently added to that identity.

## 2. One actual receiving channel pays the entire fine observation

The chosen observation tail satisfies `r_H<=C r`. Natural convolution
therefore gives `(r*r_H)(y)<=C r(y)`. Applying this both at `y` and
at `2v-y` proves `K_H(v,y)<=C K(v,y)`, with total rate still
`kappa(v)`. This is kernel domination, not two actual sequential jumps.

It makes the canonical ordinary receiving version `b^tr` legal on
the observation-composed source measure. Expanding its squared loss
and conditioning at the original incoming state eliminates the cross
term. The incoming error is exactly the weighted ordinary risk
`r(M kappa)`, and the remaining square is bounded by the ONE actual
channel's receiving energy. The latter is a subpart of the full native
jump energy, so its age integral is at most `D`. This proves ERN13--14
with the displayed constants and without any source-count factor.

The fine limsup follows from actual stochastic continuity and weak
continuity of the bounded gain kernel: the reflected receiver varies
by a continuous translation, and `kappa` is bounded continuous.
Bounded continuous candidate estimators give precisely a limsup of
Bayes risks. The source correctly avoids asserting preservation of
the even refreshed posterior by the vertical observation; unlike the
product case, it is ERN12--14 that pays this face.

## 3. Coarse face and the unresolved action

At original age zero, the product half has exactly the factor
`epsilon_s int r_0 r /2` in ERN16. It is fixed and strictly positive.
The per-color source masses and tightness in DCA apply on the same
observed birth strip. Homogeneous Bayes risk is monotone when a
colored positive measure is added, so the full even refresh inherits
the product half's positive coarse floor. The stated positive-copy
total-variation limit retains the true source receiver.

All relevant actual times stay before the original cap, and original
exit allowances stay in `D`. For `sigma>1`, the two gain means are
zero and `2v`, giving `v kappa(v)` after the half-sum. This does not
identify the phase flux with the receiving velocity times the gain
measure; the source explicitly makes no such identification and
infers no transport sign. For lower stable orders it asserts no
absolute mean at all.

Accordingly ERN supplies a valid nonnegative functional with paid
native and structural faces and complete relative collision control.
The same combined transport estimate in ERN9 remains an independent
mathematical obligation. The audit does not turn its conditional
Gronwall criterion into a target resolution.
