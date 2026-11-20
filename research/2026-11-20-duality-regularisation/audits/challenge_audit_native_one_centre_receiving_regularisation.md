# Independent audit of OCR34: native one-centre receiving regularization

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `../notes/mollification_native_one_centre_receiving_regularisation.md`,
exact Git blob **26335f1b58d610186129b4d3e03395256a3a29f5**.
Verdict: **NO_GAP_FOUND in the stated compact receiving/source-weighted scope**.

I read the complete candidate and reopened ZBU32's literal height
and global barrier formulas, blob
**13364903477669cc33c67f721b252a011b191c57**. The recent native
source and posterior notes used here have already been read fully.

For a source v and receiver u in B_V, the reflected receiver 2v-u
lies in B_(3V). Its native lower bound, together with the exact
paired difference, gives
`f_i(u)<=|delta_(u-v)^2W(v)|+2F_i(v)+C alpha+Cdelta_j`.
The lower bound for f_i(u) converts this to an absolute bound.
Since the normalized ball density is bounded by C V^sigma times
the stable increment density at all such source/receiver pairs,
O4 follows on the actual original source. It does not require a
first-difference estimate for W.

The compact mollifier in O5 samples only B_V, and its kth derivative
has supremum C delta^(-d-k). Multiplication by the ball volume gives
the asserted V^d factor. Integration on the original source then
proves O6 without changing either the source row or carrier.

The marked physical jumps in O7--9 use a finite submeasure of the
actual kernel. Their conditional receiver is exactly the uniform
ball, and intensity is at most rho_V. There is no need for the
residual marked law to preserve evenness because the complete
physical process has not changed. Its compensated-count identity
gives E N_T^2<=rho_V T+(rho_V T)^2, so the positive probability
bound follows from the stated lower occupation assumption,
without independent Poisson increments.

The recent-cohort cap is valid for a cohort retaining at most one
mark per path and carrying the stated 1/h normalization.
It only controls later source costs. It does not equate those
costs with birth receivers or a free-flight law.

The last section correctly retains the material/spatial problem:
velocity mollification samples changed sources and has a kinetic
commutator, so neither (TW)_delta nor T(W_delta) is controlled by
the old source integral merely from O6. The result repairs the
odd-centre receiving issue for the literal native height, but does
not by itself supply the two-flight comparison required for closure.

