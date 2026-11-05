# Independent audit of the averaged-initial-velocity focus interface

Date: 2026-10-27. Reviewer: /root/viscosity_approximation.
Candidate: averaged_velocity_terminal_focus_interface_20261027a.md,
whole-file Git blob 74bea8456d1e2343756c5be4676415a7528a8630.

VERDICT: NO_GAP_FOUND in AVF2 and AVF3, conditional on the precisely
quoted saved FT1 concentration theorem in AVF1.

This is a separate written reconstruction of the new interface, not a
new audit of FT1's internal two-scale proof. The full candidate was
read. The reviewer checked the all-dimensional kernel, actual
finite-proposal construction, fixed initial fibre, limiting terminal
identity, and total-variation contraction directly. No numerical or
formal verification is claimed.

## AVFA1. Exact target kernel and actual process

The strict interior coefficient bounds allow one fixed
\(\delta>0\) with
\((1-\delta)\bar\lambda\geq\lambda\) and
\((1+\delta)\bar\Lambda\leq\Lambda\). Hence
\(c_N=q_N/q_0\in[1-\delta,1+\delta]\) preserves both original bounds.
Replacing the scalar argument by
\(a[x_1+(T-t)v_1]\) and the jump argument by \(a(T-t)w_1\)
preserves increment evenness in the complete vector \(w\).

For fixed \(N\), every nonconstant shell has
\(|a(T-t)w_1|\geq u_{\min,N}>0\), so
\(|w|\geq u_{\min,N}/(aT)\). Thus the total state-independent proposal
rate outside this radius is finite. The constant stable process below
it and measurable acceptance of the dominating proposals construct
each original process. The proposal rate is allowed to depend on \(N\).
There is no deleted lower-scale noise.

The transverse integration is exact:

\[
 \int_{\mathbb R^{d-1}}(w_1^2+|w_\perp|^2)^{-(d+\sigma)/2}\,dw_\perp
       =c_{d,\sigma}|w_1|^{-1-\sigma}.
\]

The focal coordinate has zero continuous transport and jump
\((T-t)w_1\). A change of variables gives precisely the clock
\(q(t)\) in AVF2.2. No residual initial velocity variable enters this
autonomous scalar equation.

## AVFA2. Full fibre and terminal concentration

For deterministic \(X_0=0\), an interval of length \(P/T\) in \(V_{0,1}\)
pushes under \(aT V_{0,1}\), \(a=2\pi/P\), to Haar probability on the
circle. Choosing the other velocity coordinates independently with
one fixed bounded compactly supported density gives the asserted full
dimensional density. The same initial law works for all \(N\).

The real identity
\(Y_t=X_{t,1}+(T-t)V_{t,1}\) gives \(Y_T=X_{T,1}\).
For each fixed member of the family the constructed velocity path is
cadlag on the compact time interval, so the terminal identity also
follows from the left limit. A jump at the deterministic time \(T\)
has zero probability because its compensator is absolutely continuous
in time. The deterministic operational time converges to \(q_N\).
The quoted FT1 theorem therefore yields AVF2.3.

For any fixed bounded box, the periodic receiving slabs have volume
tending to zero. A uniform maximal \(p\)-moment, with
\(0<p<\min(1,\sigma)\), follows by splitting at jump size one: the
small-jump martingale has a bounded second-moment maximal estimate,
and large jumps have bounded \(p\)-moment intensity. This gives one
fixed spatial box carrying all but any prescribed \(\epsilon\) of the
terminal mass, uniformly in \(N\). Consequently the fixed-terminal
spatial laws are not uniformly integrable.

Likewise, if every such law dominated \(c\,1_B\,dx\) on one fixed
bounded positive-volume \(B\), its mass outside the periodic receiving
slabs would remain at least \(c(|B|-o(1))\). This contradicts AVF2.3.
The conclusion concerns a universal fixed reference floor, not a
reference measure depending on the particular kernel.

## AVFA3. Mutual overlap is correctly distinguished

For the single-focus class, let \(J=V-V_0\). Both the accepted jump
decisions and the update

\[
  Y_t=Y_0+\int_0^t(T-r)\,dJ_r
\]

depend on the starting state only through \(Y_0=x+TV_0\). This follows
by induction over the finite proposal times, with the shared additive
small-jump path between them. Thus there is one terminal Markov kernel
\(P_{0,T}\), independent of the decomposition of \(Y_0\) into \(x\)
and \(TV_0\).

The starting focal density is exactly
\(q_x(y)=T^{-d}\rho((y-x)/T)\). Since \(X_T=Y_T\), both laws are
\(q_xP_{0,T}\) and \(q_{x'}P_{0,T}\). The elementary contraction
of total variation under a Markov kernel proves AVF3.3 with the factor
\(1/2\) appropriate to the candidate's probability-TV convention.
For equal uniform rectangular boxes, their common initial focal mass
is the product of the relative overlap lengths, proving AVF3.4.
The \(W^{1,1}\) translation estimate follows by integrating the
fundamental theorem of calculus.

The terminal velocities are not coupled to coincide. This is exactly
the candidate's spatial conclusion. General \(k(t,x,v,w)\) retains
the hidden \(V\) coordinate and does not satisfy the autonomous focal
representation; the candidate states this obstruction explicitly.

No claim about arbitrary projected spacetime occupation, the full
same-kernel overlap problem, or the exact Holder target follows from
the audited interface.
