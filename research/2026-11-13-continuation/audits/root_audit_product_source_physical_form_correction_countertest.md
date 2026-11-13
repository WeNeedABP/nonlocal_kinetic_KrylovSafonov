# Root audit: physical-form correction to the product-source transport test

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: SRE v1, exact blob dfef93bcf92f7fdf13191cb8f82e43495252377b.
Source: notes/actual_product_source_physical_form_correction_countertest.md.
Verdict: **NO_GAP_FOUND for the stated pointwise corrected-inequality countertest.**
This addendum does not establish temporal persistence or a native counterexample.

## 1. Frequency choice

I read SRE in full after reconstructing SRF v1 and writing its audit
b792dee22e808674b0e45f5b20f26660764eda5e.
The SRF Fourier localization uses tau sqrt(k) tending to zero,
sqrt(k) much larger than t=k tau, and the output-edge exponential
exp(-c/tau) dominating all displayed signal and derivative factors.
The new choice k=exp(3t), tau=t exp(-3t) satisfies these requirements.
All relative errors in the affine coefficient and its output derivative
therefore still vanish.

The positive current is asymptotic to a fixed constant times
exp(t)t^(-3), while the adjacent-gain term divided by tau is smaller
by a factor of order 1/t. The strictly positive Gaussian restoration
is justified at each fixed pair by SRF's global continuity proof.

## 2. Same actual retained forms

The observation O is independent of V at the genuine product birth.
Thus A=Var(D|O)>=v2 and b^2 A<=E[f_k^2|O]<=a^2. This is uniform
in all parameters, including the positive Gaussian error.

For the small form, a physical velocity jump changes the affine
predictor by b(O)w. The subexponential ground-state ratio is uniformly
bounded for |w|<=1, and the stable small second moment is finite.
This proves the stated uniform small-energy bound.

For the large form, the incoming product factor r0(v)g(v)/a0
cancels the denominator of the true natural multiplier. The remaining
kernel K0(u) is at most one because the original receiver has mass one
and the truncated density |u-v|^(-1-sigma) is bounded by one on
|u-v|>1. No natural large-rate bound is used.

At the fresh receiver u, the residual decomposes exactly as

    I-E[I|O]+b(O)(Y-E[Y|O])-b(O)u.

Its conditional square is bounded by C(1+u^2) using b^2 A<=a^2
and A>=v2. Integration against g(u)K0(u) is finite uniformly,
giving the claimed full receiving-form bound. This calculation
retains every receiver.

The stronger statement about the absolute complete physical current
also checks. The small affine generator is b(O) times the bounded
canonical small drift; its cross term is bounded by Cauchy--Schwarz.
The small potential is bounded. The combined large action is exactly
the negative receiving form plus the bounded ORIGINAL outgoing
large rate times the residual square. Splitting the unbounded
natural large rate from its reaction is unnecessary and is not done.

## 3. Consequence and boundary of the test

E1<=1/4, both retained forms stay bounded, and the adjacent-gain
term divided by tau is o(T1), while T1 tends to positive infinity.
Therefore every fixed nonnegative triple C0,C1,C2 eventually fails
the proposed corrected pointwise estimate SRE10.

The experiment is a legitimate product input of the algebraic
SPC-G interface. It is not shown to occur after a buffered native
kinetic evolution with the common near-bit field. In particular,
the calculation does not control how long the positive pulse lasts.
Signed spacetime estimates, cross-degree cancellations, and native
fidelity remainders remain possible. The original Hölder target
is unchanged and unresolved.
