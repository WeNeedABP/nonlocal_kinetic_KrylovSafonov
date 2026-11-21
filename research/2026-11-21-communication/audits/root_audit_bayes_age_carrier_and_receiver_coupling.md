# Independent root audit of RAC36

Date: 2026-11-21 UTC. Reviewer: `/root`.
Frozen source: `../notes/current_bayes_age_carrier_and_receiver_coupling.md`,
Git blob `66130f9d18fe61224befd3a70f0b5fb44c35424f`.
Result: **NO_GAP_FOUND in the stated fixed-source, two-age scope.**
This is not an audit of a completed kinetic communication proof.

## Inputs actually checked

I read the complete frozen RAC36 and SRJ36 v2
`91938dc8f0d3c5d7d19e9561bda0be3855fd001d`, including SRJ's
constrained-height branch and exact normalization. I separately reread
the complete CBF32 source
`5a96f340370216b76984fd1ae61193d06bb373ba`, particularly its Levy
measure, monotone birth profile, and two distinct generators. I had
previously checked SMH36's exact scalar minimizer and boundary factor.
I did not develop RAC's Bayes affinity argument; this review reconstructs
it from its stated observation coupling.

## Reconstruction

Normalize the finite weighted prior temporarily to a probability.
The degradation property gives E[I|Y1,Y2]=p1 and E[p1|Y2]=p2.
Thus e2=e1+(p1-p2), E[e1(p1-p2)]=0, and
E[e1 e2]=E[e1^2]. Multiplying back by the prior mass proves both R3
identities with precisely the note's unnormalized D's.

For a fixed latent source, both errors have the same sign: nonpositive
when I=0 and nonnegative when I=1. Conditional Cauchy--Schwarz therefore
gives sqrt(W1 W2)>=g(H) E[e1 e2|omega]. Integration gives D1, not a
square or a differently normalized quantity. Division by sqrt(D1 D2)
proves R4. Applying Cauchy--Schwarz to the product of the sum and
difference of the square-root densities yields
TV<=sqrt(1-Aff^2), and hence the exact common-mass bound R5.

For the observer, express CBF's measure on the slope interval [-h,0].
Increasing h adds a positive interval and increases the birth profile
on the common interval. Consequently M_h2-M_h1 is a positive symmetric
Levy measure, whose integrability follows from domination by M_h2.
Its infinitely divisible law gives R7 directly. This argument uses
the unamplified factor only; it does not appeal to the harder amplified
factor theorem. The distinction between age generator A_h and the
vertical boundary row B_h is retained throughout.

At one actual source/mark, division of R_j by W_j gives the objective
r_j g(Y)/g(H)+b_H(Y-H) minus Phi_Q(r_j). Adding the two objectives
uses the same actual Y and the same b_H. Minimizing their sum proves
R9 with the arithmetic mean of the ratios. SRJ's curvature bound on
the declared moderate interval gives (4/3) log cosh((log r1-log r2)/2).
There is no global logarithmic lower bound on the boundary branch.

Finally, each normalized current is an integral of R_j/W_j against
nu_j and the original physical mark kernel. Both integrands are
nonnegative. Restricting to nu1 wedge nu2 is therefore legitimate,
and the pointwise two-ratio inequality proves R11. The same actual
conditional receiving-height law occurs at both ages. Finite-annulus
restriction followed by monotone convergence is sufficient for the
nonnegative statement. Signed-current subtraction still requires the
separate integrability ledger.

## Scope checks and remaining obligations

The common latent prior, immutable bit, fixed physical time, and common
actual row are essential. The result compares two source measures; it
does not replace the physical dynamics by either normalized measure.
The source common-part bound does not automatically survive restriction
to moderate ratios, legal unstopped sources, or an arbitrary sequence
of ages. Adjacent-age overlap can coexist with eventual concentration
on rarer latent sets.

The allocation warning in R11 is necessary: the integrated receiving
excess and within-output Jensen gap are distinct, whereas two estimates
of the same integrated excess require explicit fractions. No age or
physical-time derivative of the normalized carrier has been computed.
Paying the full vertical copy current, including transport and selection,
remains open. Subject to these explicit limitations, the proof supplies
the claimed quantitative two-age carrier without an extra uniform
integrability premise.
