# Independent audit of the shifted angular crossing barrier

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Source: `root_angular_critical_crossing_barrier.md`, blob
`be81c77cc49a19bdc871382c798c26f9bbe045f9`, complete ACB1--5.
Verdict: NO_GAP_FOUND in the stated scalar/near-scalar actual-row class.

At q_*=sigma-1 the even power's stable generator is a positive point
mass, so its Gaussian translate has strictly positive generator at
every finite angular coordinate. The Fourier signs in ACB1 are
correct; homogeneity and distributional regularization identify the
point mass. The smoothed jump integrals themselves are classical and
absolutely convergent.

The shift a>0 is decisive. For the even profile,
qE-uE' has leading term qa sgn(u+a)|u+a|^(q-1), and multiplication
by u/k makes the transport positive of size (qa/k)|u|^q at BOTH
tails. For the odd profile the corresponding leading term has the
stated opposite tail signs. Uniform differentiated Gaussian power
asymptotics justify these expansions. The possible negative transport
of the even profile is confined to a compact set, where the positive
Gaussian generator has a uniform lower bound. A small b therefore
gives ACB3 uniformly in the bounded positive scalar amplitude.

Uniform compact continuity in q and the decaying absolute stable
second-difference bound preserve this positivity for some q<q_*.
At the tails the positive transport still grows as |u|^q, whereas
the generator and its small row perturbation are O(|u|^(q-sigma)).
Thus the claimed open perturbation class follows with a sufficiently
small epsilon_0. The normalization/reflection of the current row
preserves that class; no phase-only Markov property is used.

For the lift r=(b|D|)^(1/(1+sigma)), u=sgn(D)Y/r, direct
differentiation gives exactly r^(q-sigma)(L F+b T_q F). The two
interface coefficients are M+1 and M-1, interchanged with the sign
of Y, so the D jump gives 2delta(D)|Y|^(q+1) with the required sign.

The potentially delicate origin regularization is valid. The second
Y derivative is bounded by C(|Y|+r)^(q-2), whose worst D singularity
is |D|^((q-2)/(1+sigma)); its exponent exceeds -1 because sigma>1
and q>0. The absolute jump-generator bound has D exponent
(q-sigma)/(1+sigma)>-1. A useful explicit transport bound is

    |Y partial_D U|<=C[|Y|^q r^(-sigma)+r^(q-sigma)],

which is likewise locally D-integrable. Therefore D-only convolution
gives a C1_D,C2_Y test, permits the absolute generator Fubini step,
and retains the positive interface measure. The inequality is valid
for every admissible fixed current row before convolution, so state
and history dependence are preserved afterward.

Uniform q-Holder continuity in Y pays replacement of the large-mark
tail in the local-floor version. Nonnegative test growth is bounded
by |Y|^q+|D|^(q/(1+sigma)); a higher moment q'<sigma pays stopped
Ito and endpoint uniform integrability. The one-sided visit and
buffered first-hit transfers are exactly those already audited in
BPT. No moment of order q+1 is needed.

Thus p_0=1+q<sigma is supported on a genuine near-scalar row class.
This does not conflict with PPT/GPC: their scalar unshifted power
criterion is sufficient, and the present angular transport term
supplies positivity outside that criterion. No unrestricted-contrast
or arbitrary-source conclusion is established by this audit.
