# Independent audit of full Cauchy support minorants and the sampled norm

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.

Audited source: `../notes/full_cauchy_support_minorants_and_adaptive_global_source_certificates.md`,
SCM version 1 (mathematical interface), exact Git blob
`0adbb77f8c0710be778bb1c5fb348eadb143bc0d`.
The implementation is a separate review obligation.

Verdict: **CHECKED / NO_GAP_FOUND in SCM1--15 as mathematical certificate
rules**. No floating numerical search is used as evidence for these
inequalities, and this verdict does not certify an uninspected program.

The auditor read the whole SCM note and independently reconstructed its
support, Taylor and discrete reproducing-kernel arguments. The precise
FRC v1 and IRC v2 sources/backend were previously read in full and
audited by this same worker; their bindings in SCM agree with those
reviews. The auditor did not author SCM's support-minorant or norm proof.

## 1. A complete mark integral and one unchanged selector

The periodized Cauchy identities use the original centered difference
and the full physical measure. The cancellation of sin^2(theta/2)
leaves A=(1/R) integral_0^pi |P| and L_0 f=-(1/R) integral P with no
missing factor two. A piecewise constant real mark sign with |s|<=1
therefore gives ell_s=(1/R) integral sP=-sum s_b L_b f<=A at every
phase point. Its validity is global even when it was chosen from the
value of P at one box center or is negative elsewhere.

Since d_0>=0, subtracting this lower support from either signed forcing
branch proves SCM4. In the two branch formulas the collision coefficients
are c-d_0 s_b and c+d_0 s_b, respectively, so both remain inside the
unchanged physical ellipticity interval. Both branches use the same
support s. These are bounding witnesses for the already defined global
optimal row q_*, not piecewise replacements of that row.

Certified positive/negative center mark cells may take signs +1/-1;
unresolved cells take zero and still count in the complete integral.
There is no root simplicity requirement or hidden tolerance premise.
Multiple roots and an identically zero polynomial can widen the witness
but cannot invalidate it. Allowing different witnesses on different
phase boxes does not alter the classical field or its actual source.

## 2. Exact transport differentiation and Taylor remainder

With u=x/L, the true transport is (v/L)f_u. Writing a fixed branch as
b_0+v b_1 therefore gives exactly the displayed b_0,b_1. For every
multi-index beta,

    D^beta(v b_1)=v D^beta b_1+beta_v D^(beta-e_v)b_1.

The latter term is essential and is present. The bound using max_C |v|
and Bernstein/Fourier coefficient norms thus controls every derivative
throughout C. Performing cancellation in b_0 before taking its norm is
valid and can materially improve the bound. Time restriction by de
Casteljau subdivision is optional because the global coefficient norm
already supplies an upper bound.

For z=z_C+h, the one-variable Taylor formula along z_C+s h has
remainder

    (1/p!) integral_0^1 (1-s)^p (h.grad)^(p+1) Psi(z_C+s h) ds.

The directional multinomial coefficient is (p+1)!/beta!, and the
integral of (1-s)^p is 1/(p+1). Their product after division by p!
is exactly 1/beta!. Taking |h_i|<=r_i gives the last sum in SCM9.
All lower Taylor terms except the zeroth are bounded in absolute value;
the zeroth term correctly retains its sign. This also proves the p=0
case. Convexity of the box keeps the complete segment inside the region
where the derivative bounds hold.

Hence separate upper bounds on the two fixed-support branches, together
with zero, certify H_* on the whole box without differentiating its
nonsmooth absolute integral or its moving optimal mark boundary.

## 3. Covering and honest stopping rules

A complete phase period is an upper-bound cover of the target x chart
for any L>0. Every leaf replacement must cover its parent including
boundary faces. Taking the maximum over all current leaves is therefore
valid at every finite stopping stage, even if a refinement request is
not met. Taking the smaller of a parent's upper bound and a child's
independent upper bound preserves validity. No unresolved leaf can be
discarded from the certificate.

For a lower bound from arbitrary phase centers, the additional L<=2
condition is necessary and is explicitly retained, as in corrected
IRC v2. At L=2 the missing chart endpoint is paid by continuity of H_*.
The same continuity makes equation-time and velocity boundary limits
legitimate lower bounds when such samples are used. Upper bounds may
always cover those extra boundary faces.

The certificate's exact input, arithmetic and implementation hashes,
full partition and witness contributions are part of the required
output. A budget stop is a valid enclosure but not proof that a desired
tolerance has been reached. Those implementation obligations remain
separate from this mathematical review.

## 4. Discrete Fejer reproduction and the rational norm constant

Let N>2n, M=N-n. For n>=1, the Fourier coefficients of

    V=(M F_M-n F_n)/(M-n)

equal one for every |k|<=n, including |k|=n, and vanish for |k|>=M.
In the discrete convolution of a degree-n polynomial with V, any
frequency difference has magnitude at most n+M-1=N-1. Thus the only
multiple of N which can alias is zero. This proves exact reproduction
on the N equispaced samples with any common grid origin.

Both Fejer kernels are nonnegative and have all nonconstant frequencies
strictly below N. Their discrete averages are therefore exactly one.
The triangle inequality in the signed combination gives

    (1/N) sum |V(theta-theta_l)| <= (M+n)/(M-n)=N/(N-2n).

This proves SCM13 for real or complex polynomials. Tensorizing the
exact reproducing formulas and their absolute sums proves SCM14;
a zero-degree coordinate contributes a factor one. Applying that
bound to every time Bernstein control and then using nonnegative
partition of unity gives the global solution norm SCM15 with no
time-sampling error. The rational factors and all finite evaluations
can be enclosed by directed arithmetic as stated.

The resulting M,H,Delta,delta would be rigorous data for one explicit
classical example. They do not establish the fixed-tuple, every-positive-
exponent countersequence required by the authoritative target.
