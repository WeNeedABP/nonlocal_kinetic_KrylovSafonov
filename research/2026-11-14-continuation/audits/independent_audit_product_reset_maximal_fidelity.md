# Independent audit of maximal fidelity on genuine product resets

Date: 2026-11-14 UTC. Author: /root/independent_route.
Verdict: **PSM v1 passes in its stated event-skeleton scope.**
The bound does not extend to an arbitrary physical stopping clock.

## Exact object and dependencies checked

The complete audited file is
`notes/product_reset_sampling_maximal_fidelity_for_regularized_fields.md`,
Git blob `a587239eee669bbd9123bab553df0b750a4c59f7`.

The full NGB v2 and NLA v2 inputs were read earlier in the continuation;
NGB sections 1--3 and 5--7 were checked again for this audit. In
particular the actual even channel and the pointwise future-work
identity are present in the cited NGB source, blob
`2c07b3240b5265ba83bfe59e03f373e114d57ef8`. The complete SVS source
`9dce9829c633bccbe2fe62fb62fa0976eafd9fa4` was also read to check the
stable-semigroup ground comparison used by PSM10. VSC, VSR and VWT
were independently reconstructed in this continuation.

## 1. The full future-work potential is legitimate

At a fixed native stage the physical law Q is independent of the
Bellman control cutoffs. For every starting (t,z), NGB24 gives

    F_n(t,z)-U(t,z)=E_(t,z) int_t^H J_n(s,Z_s)ds.

Its Hamiltonian bound controls the positive truncated A_gF_n up to
the displayed vanishing penalty. Local-uniform convergence F_n->F
holds on the same fixed law. At every nonzero mark the centered
increments converge; the annuli exhaust all marks. Fatou on the
joint path/time/mark measure therefore gives PSM3 from that same
starting state. No exceptional sender set is introduced. This is
a future integral estimate, not an instantaneous receiver estimate.

Before reward support F_n(t,Z_t) is a bounded nonnegative
supermartingale. Conditional bounded convergence passes the
supermartingale inequality to F. Fixed-stage continuity of F and
cadlag phase paths supply the right-continuous version needed for
bounded optional sampling. U is the stated bounded harmonic
martingale. Hence h_0=F and h_1=1-U have exactly the properties in
PSM4--5, including F-U<=h_i. For i=1, one must use 1-U rather than
mistakenly call 1-F a supermartingale; PSM uses the correct quantity.

## 2. The actual marked channel and compensation are preserved

The original density g(v)[r(v+w)+r(v-w)]dw is increment-even and
has a bounded coefficient relative to nu. NGB explicitly reserves
this full channel. After the natural transform its two parts are

    g(v+w)r(v+w)dw,       g(v+w)r(v-w)dw.

The first is exactly the constant-rate a_* product reset with
receiver eta=rg/a_*. The second is retained. Their total natural
rate is bounded, since the second integrates to
int g(u)r(2v-u)du<=||r||_infty int g. Thus all displayed finite
channel integrals and its marked compensation are legal.

For a binary i and any 0<=f<=1, the receiving loss is an affine
function of f. This gives PSM6 exactly. Pairing the ORIGINAL even
coefficient gives (1/2)int a_ev D_gf nu, with the correct factor
and no assertion of natural increment-evenness. Its absolute bound
is paid by A_gF at the true sender. The product loss is bounded by
the full nonnegative channel loss. Integrating that estimate and
using the conditional future bounds proves PSM8, with a constant
depending on the fixed horizon and control margin only.

## 3. Regularization and predictable scale selection

PSM9 is a genuine Fubini identity: g_l|F_l-i| equals
P_l[g|F-i|], then the symmetric convolution transfers onto r.
The comparisons g_l comparable to g and P_lr<=C_Lr convert the
left side into the actual product weight eta, proving PSM10.
For the exact stable alternative, SVS16 gives the same comparison
and P_ar<=exp(CA)r. Neither argument loses a negative power of
the positive smoothing scale.

At an actual product event, a premark-predictable l or a is fixed
when the receiving velocity is integrated against eta. Thus the
pointwise receiver comparison applies conditionally, then marked
compensation and PSM8 give PSM11. A scale chosen after seeing that
new velocity would not be covered; PSM explicitly forbids it.
Allowing the predictable rule to use the original label does not
alter the law: this is an estimate, and conditioning fixes that bit.

The sum over actual events is nonnegative and finite almost surely
on the fixed horizon. Its maximum is bounded by its sum. Markov's
inequality gives PSM12, and a post hoc choice of a problematic event
is valid because the maximum already includes all events. The
initial product source is separately paid by the same convolution
identity and native source fidelity. This verifies PSM13.

## 4. Scope that must remain attached

Optional sampling of F and U gives a bound on the conditional sum
of FUTURE product-event errors after a bounded stopping time. It
does not bound the instantaneous F_l error at that stopping time.
The finite-rate event skeleton is not dense, and its receiver law
cannot be inserted at a spatial crossing without changing the law.
No residence-time estimate between events is proved here.

Consequently PSM is a valid simultaneous genuine-event upgrade of
the same-field source fidelity. It supplies no arbitrary crossing
trace, no common spatial occupation component, and no resolution of
the exact target by itself.

