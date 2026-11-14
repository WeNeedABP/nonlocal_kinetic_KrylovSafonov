# Independent audit of the coupled-cost square cancellation

Date: 2026-11-14 UTC. Auditor: /root/independent_route.
Result: **PASS for the exact displayed total-variance coupling.**

Exact source: `notes/coupled_cost_square_cancellation_in_the_actual_observation_ledger.md`,
blob `6db574d98f38d25abb49f70eb1efd498c6ee1c97` (CQS v1).
Exact chain-rule input FQI was independently audited at
`b570444daa55b2a21c67dd04c8352c2f208379bd`; the original fixed-output
ledger RBE was reconstructed earlier in this run at
`4b0ab86d1c1b91b6762a6d1ffba6a3ef03f7d9a6`.

The weighted total-variance identity is exact with one common input
experiment: q_0=E_N k_0, q_1=E_N k_1, S=k_0+k_1, and r_*=q_0/(q_0+q_1).
Both E_N Psi+E_N[S(f-r_*)^2] and R_cost expand to
int q_0-int q_0^2/(q_0+q_1). No interpretation of the cost weights as
new native colors or a changed physical population is needed.

The concave supporting-plane remainder supplies the full receiving
square with rate Q^(gK). Splitting that generator into Q and its K
commutator produces a SIGNED remainder with rate Q^(gK)-Q; adding it
to the native square gives exactly the bridge square. This verifies
CQS7--8, including the canonical compensation and all large marks.
The signed-rate square cannot be omitted or assigned a sign.

Differentiating the output perspective centers its own r_* derivative.
The source test is the same parent L_*=(1-r_*)^2 k_0+r_*^2 k_1.
Subtracting the exact E_N Psi equation leaves the positive complete
square in CQS10, the potential ell times S(f-r_*)^2, and the literal
source with the same test. The cost-pair square therefore cancels
identically when the two terms are recombined. This is a statement
about this precise algebraic coupling, not every possible use of the
separate negative square estimate.

Keeping the original posterior u instead gives derivative
2 int p_S(u-r_*) partial_t u, with the sign in CQS12. It does not
change the square cancellation. Any estimate of that residual must
use its actual fixed-prefix value and work bounds; the audit does
not convert a bounded cost error into a native-vanishing error.

For deterministic discounted hazard kappa(T,t), inserting
D_Q k_i=kappa(k_i-c_i) produces exactly kappa R_cost minus its
displayed current-cost term. The complete K commutator, potential,
and source remain. At the explicitly formal classified vector
k=c=(I,1-I), these two native terms cancel and L_* is the original
(I-u)^2. This checks the calibration without asserting the vector
is a realizable common native field. The terminal ground reaction
in ell consequently has no new sign from this identity.

Actual source and exit faces must be kept as in the source note;
initial or terminal boundary changes are not silently replaced by
an infinitesimal interior source formula. The stated finite-stage
and weak-passage convention retains those faces.

No correction is requested. The exact canceled square must not be
counted twice. A different signed receiver/forcing mechanism remains
open, as does the authoritative kinetic Holder target.
