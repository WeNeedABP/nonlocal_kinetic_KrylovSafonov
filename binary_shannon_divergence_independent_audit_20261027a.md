# Independent reconstruction of the binary Shannon full-clock divergence

Date: 2026-10-27. Reviewer: /root/near_local_audit.
Candidate: `binary_shannon_full_clock_divergence_20261027a.md`,
`fca40420347bc4b47dd94764d3f75f8975cc4017`.
Result: NO_GAP_FOUND in BSD1--BSD4 within the stated frozen Gaussian
observation experiment. The favorable concavity observation was shared
before the author wrote the note; the tail and horizon calculations
below were independently reconstructed from the frozen text.

For equally weighted atoms at spatial coordinates +/-d and velocity
zero, observation covariance 2aC gives the sufficient statistic of
variance 2aB and log odds l=dS/(aB). At the positive atom,
l=D+sqrt(2D)Z with D=d^2/(aB); a velocity jump w changes it by bw,
b=d mu/(aB). Thus both the factor two in the variance and the velocity
coefficient are correct. The scalar Shannon scores
psi_1(l)=-log(1+exp(-l)) and psi_0(l)=-log(1+exp(l)) are concave,
1-Lipschitz, and have second derivative of absolute value at most 1/4.
Conditional centering gives nonpositive finite-q first variations even
if the two mark laws differ.

For the common Gaussian mark, the fixed-h current has magnitude at most
C min(b^2 q,|b|sqrt(q)). Conversely its wrong linear tail gives magnitude
at least c|b|sqrt(q)-C E(1+|l|) for large q. The full q integral therefore
diverges to minus infinity at every fixed h when sigma<=1, whereas it
is absolutely finite at fixed h when 1<sigma<2. The latter statement
uses both ends of the current-size range: q at zero costs q, and q at
infinity costs sqrt(q).

For the remaining order range, on the positive-label event
D/2<=l<=2D and for z=|bw|>=4D, the centered Shannon second difference
is at most -z/4 once D exceeds a fixed threshold. The event probability
is uniformly positive for all large D. Its stable tail integral is
therefore bounded above by

    -c |b| integral_(4D/|b|)^infinity r^(-sigma)dr
          =-c_sigma |b|^sigma D^(1-sigma).

There is no discarded positive contribution: each centered second
difference is nonpositive by concavity. The same lower magnitude can
be obtained from the single annulus whose radii are 4D/|b| and twice
that value, so it is not a cancellation claim about the far tail.

Under the copied marginal scaling B_h=h^(2+2/sigma)B and mu_h=h mu,
the last expression has exactly the scale

    d^(2-sigma) mu^sigma/(aB) h^(sigma-2-2/sigma).

The exponent equals -1-(1+1/sigma)(2-sigma), strictly less than -1.
A fixed positive-probability copied event with B and mu bounded above
and bounded away from zero makes the constants and the large-D
threshold uniform for a in a compact positive interval. Nonpositivity
on all other events permits Tonelli for the negative current. Thus the
lower-horizon divergence and its displayed power are valid without
assuming one copied path rescales simultaneously at all h.

The conclusion concerns the separated Shannon FIRST VARIATION. Bounded
binary entropy does not prevent that piece and its nonnegative
perspective remainder from both being infinite. The note correctly
avoids claiming a failure of every regularized entropy argument, any
actual-time balance, or the mathematical target. It rules out importing
the favorable two-Gaussian-atom Jensen sign as a finite all-current,
all-horizon passive budget.
