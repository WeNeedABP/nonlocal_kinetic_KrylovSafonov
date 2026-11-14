# Independent audit of the inner Bellman exponential resolvent

Date: 2026-11-14 UTC. Auditor: /root/independent_route.
Result: **PASS at the stated discounted-value, conditional-work, and finite-classical compensated-trace scope.**

Audited source:
`../notes/inner_bellman_exponential_resolvent_preserves_native_gap.md`,
exact Git blob **a415e483b57b8bf4e1ccfda5c5bce4915054e92a** (BER v1).
The source was read completely and its constants and limit scope were
checked against the precise NGB7--9 Hamiltonian and NCG2--4.

## 1. Strict barrier and unchanged two-sided gap

With the original control radius r, NGB's even control convention is
L_b^g f=(1/2)int b D_gf nu. Original envelope curvature has coefficient
r/2; an inner perturbation of size r/2 spends at most r/4. Passing the
classical annular inequality at this fixed law gives the prereward
supermartingale H_i+(r/4)int A_gH_i. The annulus concerns the control
only, so no physical large receiving term is removed in this passage.

For the discount d(s)=exp(-(s-t)/delta), integration by parts gives

    E^b[int d S_(a,i)/delta +d(T_b)H_i(T_b)]
    <=H_i(t)-E^b int d [(r/4)A_gH_i-(S_(a,i)-H_i)/delta].

The SVS bound |S_(a,i)-H_i|<=C_* a A_gH_i and C_*a/delta<=r/8
therefore prove BER4, including its retained positive curvature.
Taking the supremum preserves E_i<=H_i. The zero-control value G_i
is a legitimate common lower bound. Its signed supermartingale-loss
telescope gives the stated pointwise and conditional time-integrated
H_i-G_i bounds; positivity from the strict barrier makes these usable
without an absolute-value ambiguity.

Both smoothing and baseline future averaging preserve constants.
Since H_0+H_1=1+Psi, the same zero control gives G_0+G_1>=1.
Together with E_i<=H_i, this proves the exact gap contraction
0<=E_0+E_1-1<=Psi. It does not assert that the new pair brackets U.

## 2. Compensated classical source trace

The finite-annulus discounted Bellman equation has the sign

    D_Q E_n+J_n(E_n)=(E_n-S_n)/delta.

The penalty is nonnegative, vanishes at zero control, and is bounded
by its stated approximation error. Smooth forcing/terminal comparison
therefore gives -e_n<=E_n<=H_i+e_n; the harmless definition of e_n may
absorb a fixed factor. This is enough to integrate the absolute value
of the COMBINED left-hand side against the receiving measure in BER11.
No trace of either summand separately is needed.

For the inner radius r/2, the exact Hamiltonian in fact has coercivity
(r/4)A_(g,n) up to its penalty; BER's weaker r/8 lower bound is valid.
An even perturbation of size r/8 spends at most r A_(g,n)/16. Thus a
fixed positive fraction of curvature survives in BER12. Discarding
the nonnegative forcing S_n uses the correct sign. Approximation
errors here are removed at the fixed receiver and positive prefix;
posterior-dependent nonnegative tests are legal only with the stated
integrability. The displayed small blend of q_V and q_W stays inside
this margin, but does not replace the whole receiver row.

## 3. Conditional future work and full limiting scope

Integrating the classical equation along the unchanged baseline gives

    E int J_n =E_n(t)-E H_i(T_b)
                      +delta^(-1)E int(E_n-S_n)+o_n(1).

The first difference is at most W_i=H_i-U_i because U_i is harmonic
and H_i(T_b)>=U_i(T_b). The second is bounded above by
C_*(a/delta)E int A_gH_i. The original envelope work bound therefore
proves BER13. In addition,

    |E_i-S_(a,i)| <= H_i-E_i+|H_i-S_(a,i)|

and BER7 give BER14. These are the correct ingredients for total
absolute ordinary generator work and the bounded semimartingale
square estimate. Full jump-square work is bounded by C H_i, not
silently by the smaller two-sided gap.

Compact convergence and nonnegative full-mark Fatou retain the
centered-curvature future potential. They do not by themselves identify
the entire limiting Bellman compensator as a pointwise density. BER
explicitly restricts its literal generator-plus-curvature source trace
to the actual classical stages and requires the nonnegative compensator
to remain in any limiting signed use. This qualification is essential
and is correctly included.

No correction is requested. The result supplies a genuine strict
barrier and compensated source interface. The unresolved spatial
parent/receiver commutator and full q_W versus q_V replacement are
outside its scope; the proof does not claim either one.

Audit independence: the auditor reconstructed the discounted barrier,
gap order, Hamiltonian constants, conditional telescope, and source
trace from the displayed equations. The underlying EGR note was
written by the auditor; the inner-control Bellman construction and
strict curvature argument being audited were written by /root/repo_setup
following /root's proposal.
