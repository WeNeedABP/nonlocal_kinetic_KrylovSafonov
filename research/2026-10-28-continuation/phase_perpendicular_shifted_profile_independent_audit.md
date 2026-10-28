# Independent audit of exact time encoding in a shifted profile

Date: 2026-10-28. Auditor: /root/lph_audit.
Source: `phase_perpendicular_shifted_profile_reduction.md`, Git blob
`2997d1dd7eea022ff799a5341ca981d87b27c625`.
Verdict: **NO GAP FOUND**, importing the separately audited LAR localization
and its fixed-scale final covering argument. This is an alternative proof
of the PAF implication, not a proof of the unrestricted target.

The profile F_N(t,x,v)=g(t+v2/N,x1,v1) and kernel amplitude
a((v2+Nt)/N,x1,v1,w1) use exactly the same shifted time tau. The kernel
is jointly increment-even and separately even in w2. It remains in the
perpendicular-acceleration class with the claimed dimension-adjusted
stable constants, for every N.

To verify the operator decomposition, pair the full two-dimensional
increment and also use w2 reflection. Subtract the one-dimensional
centered v1 difference at time tau. The remaining term is precisely
one half of the integral of

    g(tau+w2/N,x1,v1+w1)+g(tau-w2/N,x1,v1+w1)
                                      -2g(tau,x1,v1+w1).

Its absolute value is at most min(M2 w2^2/N^2,4M0). Thus the remainder
is absolutely integrable at zero and infinity, independently of the
original symmetric cutoff. The subtracted v1 term is handled using
its centered difference, which is also absolutely integrable against
the stable kernel; integrating w2 yields exactly c_sigma |w1|^-1-sigma.
No unsupported Fubini step is applied to an uncentered principal value.

For the remainder, integrating the stable upper bound in w1 gives a
constant times |w2|^-1-sigma. Splitting its integral at
|w2|=N sqrt(M0/M2) proves

    ||R_N|| <= C Lambda N^-sigma M2^(sigma/2)M0^(1-sigma/2),

with zero cases handled directly. This uses no regularity of the
amplitude. Transport differentiates tau only through its time variable,
so T_2F_N=T_1g(tau,x1,v1), and the source is exactly h(tau)-R_N.

The equation-time buffer is essential and explicitly supplied. On the
unit equation cylinder |v2|<=1, so tau differs from t by at most 1/N.
For each fixed prepared profile, choose N sufficiently large to stay
inside its own positive buffer. The entire velocity exterior is bounded
by M0 through the global bounded smooth time extension. At x2=v2=0 the
lift equals g exactly on the original one-dimensional interior; its
Euclidean distances are unchanged. Sending N to infinity removes the
individual M2 from the resulting structural estimate.

PST3 preserves the authoritative C1-time classical scope. LAR supplies
an individually buffered compact classical profile and an extremal
sandwich with structural source bound. Compact time/phase extension and
mollification give uniform convergence of the required jets, including
D_v^2. The normalized centered-difference argument with weight
min(|w|^2,1) then gives uniform convergence of both extremal operators.
The bounded-velocity transport converges uniformly as well.

For each smooth profile, choosing the minimizing/maximizing stable
amplitudes by the sign of its centered difference is measurable and
even. Projecting its transport value onto the extremal interval and
mixing those two amplitudes gives an exact equation with source at most
the sandwich error, including when the interval collapses. Thus no
coefficient approximation is needed.

The order of limits is correct: first N tends to infinity for each fixed
smooth profile, then its mollification scale tends to zero. The possibly
shrinking time buffer and possibly increasing individual time derivatives
never enter the limiting structural bound. LAR's existing fixed-patch
covering recovers the complete unrestricted one-dimensional statement.

The source correctly claims only a reduction: a uniform theorem for the
transverse-dominant accelerated class would imply the unrestricted
one-dimensional target. It does not establish that premise or produce a
counterexample.
