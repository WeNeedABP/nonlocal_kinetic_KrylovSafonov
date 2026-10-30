# Independent audit of the recent transport covariance debit

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: `scalar_recent_transport_covariance_debit.md`, frozen blob
`83a68b57570be1a51812a4c9326978c6620226a7`.
Verdict: **NO_GAP_FOUND**. I read RCV and its full RTE input
`f7feeb2443fc758a98eab3fa57169c9739912b00`; I did not participate in the
proposed covariance or heat calculation.

For the common posterior, C=m Cov(b,r0) is exact. Vector
Cauchy--Schwarz gives |C|^2<=m^2 Var(b)Var(r0), and the cap on r0 gives
Var(r0)<=r/delta-r^2. Division by n=mr proves precisely the nonnegative
factor m Var(b)(1/delta-r), with no independence assumption. Strict
positivity and finiteness of the Gaussian convolutions follow from the
finite nonzero measures and the actual finite second moment.

The Hessian of F(n,m)=n log(n/m)-n+m gives the quadratic spatial form
n|grad log n-grad log m|^2. Since both arguments solve the SAME heat
equation, differentiation gives the negative one-half relative Fisher
term in RCV2.1. Integration against a compact cutoff retains one-half
int E Delta chi. The cap r<=1/delta bounds E by C_delta m uniformly
in the heat parameter, so the global boundary term tends to zero on
every positive compact heat interval. Increasing nonnegative cutoffs
and the integrated identity justify the full Fisher integral and both
finite endpoint entropies.

Young's inequality yields exactly eta/2 times the Fisher density plus
the displayed variance debit divided by 2 eta. The physical entropy
identity has the commutator with the sign stated in RTE; taking its
absolute value is therefore a valid upper payment. A simultaneous heat
variance increasing at rate eta pays that term only while retaining
all physical source, time and spatial boundary contributions.

The fixed-prior variance tends to zero by the stated bounded continuous
L2(mu) approximation: conditional expectation minimizes the squared
error, and Gaussian translations of the bounded continuous approximant
converge in mean square. This gives no rate relative to delta. The
finite-second-moment premise is not available for unrestricted stable
tails without a paid subsystem, and a singular-component restriction
does not preserve a transport equation automatically. RCV explicitly
keeps both limitations. It identifies a debit rather than removing it.
