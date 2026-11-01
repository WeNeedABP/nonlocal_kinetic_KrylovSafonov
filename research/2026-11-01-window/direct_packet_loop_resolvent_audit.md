# Independent audit of loop resolvents and the kinetic metric

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `direct_packet_loop_resolvent.md`, blob
`d9cedd3be5f20daa7f1dcda3c82ea3b9b53fa755`.
Outcome: **PASS at the stated scopes.** The mark-dependent examples
obstruct velocity-frequency operator estimates, not spatial occupation.

For mark-independent symmetric Fourier probability P, normalization
of the stable mark integral gives exactly q convolution by P away
from the frozen zero frequency. The source explicitly stops the
physical chain at zero and distinguishes an unrestricted convolution
upper extension. The Green norm and Dirichlet identity are exact.
The first-return kernel sums the first event followed by a killed
excursion; its mass is at most q and symmetry transfers this row
bound to columns. The compressed inverse identity is the standard
block elimination identity and follows directly by solving the two
block equations.

The Fourier energy differentiates <f,Mf>, with M=I-q C_P positive
self-adjoint and commuting with the transport -xi.grad_eta. Its
collision contribution is -2 integral lambda|Mf|^2, as claimed. The
transport-invariant extension has a correct bounded-Borel argument:
at y=x-tv, a_init is fixed and a collision sends (y,v) to
(y-tw,v+w). These translations preserve Lebesgue measure and their
inverses use -w. Conjugation by a_init^(1/2) therefore gives a
negative self-adjoint finite-cutoff operator. The uniform energy
bound passes to natural cutoff limits by weak lower semicontinuity
at each retained mark cutoff. The source correctly avoids a claim
of uniqueness among unrelated weak solutions or smoothing from
delta initial data.

The mark-dependent fan-in uses disjoint physical bands and one fixed
coefficient. On each incoming interval I_j, H(eta w) has a structural
positive lower bound, while stable scaling cancels the normalizing
|eta|^sigma. The target indicator thus has cq-sized values on J
disjoint intervals, giving sqrt(J) operator growth and J column
growth. Positivity makes the stated quadratic form countertest
valid. It does not require independent choices of coefficient rows.

The common-weight obstruction also checks: homogeneous symmetric
translations and a nonnegative test isolate either translation by
pointwise positivity. A uniform weighted norm would force the weight
ratio bounded for almost every translated pair; Fubini makes it
comparable to Lebesgue measure, contradicting the fan-in family.
The three-edge detailed-balance ratio is indeed
H(pi/2)H(pi)/(H(pi/3)H(3pi/2))=4. Persistence on a frequency interval
avoids an objection based on changing the density at isolated points.

Finally the excessive metric is a legitimate finite L1 adjoint
potential because B1<=q. Its inequality B*m<=r m, combined with
|Bf|^2<=q B|f|^2, yields the announced sqrt(qr) norm. No uniform
comparison to Lebesgue measure follows; the source expressly keeps
that unresolved spatial-trace obligation.
