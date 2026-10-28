# Independent audit of the conserved-moment Monge--Ampere identities

Date: 2026-10-28. Auditor: `/root/final_minty_audit`.
Verdict: the four identities below and their linear combination are
correct, with coefficient exactly one in each Monge--Ampere term.

For planar convex C1 W2,1 U, write

    r=U_tt, p=U_tx, rho=U_xx,
    B0=(rho,-p), B1=(-p,r).

Both B0 and B1 have zero distributional divergence. The exact measure
identities are

    div(U_t B0)=MA_U,    div(U_x B1)=MA_U,
    div(U_x B0)=0,       div(U_t B1)=0.

For a smooth convex approximation, the two diagonal dot products are
`r rho-p²`, while the mixed dot products vanish. There is no factor
one half in these identities. On a compact buffered domain, convolution
gives uniform convergence of the gradients and strong L1 convergence of
the Hessians. Thus each gradient-component times cofactor-column
product converges in L1 and its divergence converges distributionally.
The smooth determinants converge weakly to the Alexandrov
Monge--Ampere measure. These facts prove the displayed rough identities.

For `H_c=U_t+c U_x`, expanding the four identities gives

    div[H_c(c B0-B1)]=c MA_U-c MA_U=0.

The sign is also checked directly:

    c B0-B1=(p+c rho,-r-c p)=J grad H_c,

where `J(a,b)=(b,-a)`. The ordinary bounded W1,1 Sobolev chain rule
therefore gives `H_c J grad H_c=J grad(H_c²/2)`, whose divergence is
zero. This is a consistency check, not a vanishing theorem for either
of the individual Monge--Ampere defects. Rank-one ordinary Hessians may
still have a nonzero singular Monge--Ampere measure. No source lift or
unrestricted regularity conclusion follows from the cancellation alone.
