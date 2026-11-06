# Independent audit of likelihood-capped finite resets

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas/audit_cantor`.

## 1. Frozen sources and provenance

The complete candidate `capped_reset_linear_energy_20261025c.md` was read
and independently reconstructed. Its frozen identity is:

```text
bytes: 9045
SHA-256: c367560d66a3fa2dd8c489fe469146ac01a8d178d21096ed65566d1d76d93f7d
Git blob SHA-1: 904587d099a0406943af82a1ac6e2aa88ba6ee34
```

The following exact local dependencies were also read in full. Their final
reviewed identities are:

```text
finite_reset_extremal_control_20261025b.md (FRE)
bytes: 8516
SHA-256: d1e46c7ae72edfe2cf05a591ba76062a8c379e0dcce386901e92bae94c08543d
Git blob SHA-1: 5e7d758ef83ce3e1565f6b862e2028f02dd31c29

extremal_solution_occupation_overlap_20261025b.md (ESO)
bytes: 8836
SHA-256: 3a6a7d81e65218d6cdbe0b2ddb8bdadd7d011490c0776232ab430cfe52b1c2ff
Git blob SHA-1: 703ee5648a5b10bf8878f76bc713ce770a99260a
```

The dependencies were reread completely after detecting that their local
hashes changed during the review. The identities above freeze the final
texts used. Their actual-law and receiving-value assumptions were retained,
not replaced by assertions about arbitrary raw measurable generators.
The algebra needed from FRE and ESO is reconstructed below. No assertion
about the existence of their approximating laws beyond the stated interface
is independently certified by this audit.

`refreshment_probe.md` is historical context in the candidate's final
paragraph, not a premise of CLR0--4, and was not needed. No prior audit or
author-confidence statement was used as mathematical evidence. No agents
were spawned. This audit file is the only file written; the candidate,
dependencies, and checkpoint were not edited.

## 2. Verdict and scope

**Verdict: NO GAP FOUND in CLR0--CLR4 under the expressly stated actual-law,
stopped-Dynkin, and receiving-representative interface.**

The result constructs an actual probability law by a stopped likelihood,
with original velocity jumps retained and only the finite added mechanism
disabled at a predictable cap. For fixed finite `A,J,T,C`, it gives:

- bounded path Radon--Nikodym derivative `R_T^C<=(1+A)C`;
- quantitative full-path agreement with the uncapped modification;
- the stated linear near-extremal gaps and energy bounds;
- the exact one-sided loss `2T zeta_p(C)` when transferring an assumed
  full-reset occupation overlap to the capped laws.

The statement is conditional on an existing reference law `P` with the
specified jump compensator and the bounded-test stopped formulas. It is
not an existence theorem for every raw infinite-activity measurable kernel.
The capped addition can be history-dependent and need not preserve increment
evenness; it is an auxiliary comparison law. The cap creates no positive
projected overlap. The positive full-reset overlap premise in CLR4 remains
unproved, so neither the launch target nor oscillation reduction is completed.

## 3. Original likelihood, all moments, and the actual cap

Work on the common filtered path space, including any history variables
used by the predictable added rule. Disable `j` after the pathwise stopping
time `tau<=T`. Put `a=j/K`, with `0<=a<=A`. The compensator bound gives

```text
E_P integral_(0,T] a dN = E_P integral_0^T integral j dw dt <= JT.
```

Thus the nonnegative jump sum of `a` is finite almost surely, including
infinite-activity paths. The sum of `log(1+a)` is finite as well. The
displayed exponential is the stochastic exponential with jump multiplier
`1+a` and compensation `-integral j`. It has positive finite values and,
in fact, is bounded below by `exp(-JT)` on this finite horizon.

For `p>1`, the jump formula gives the drift

```text
R_-^p integral K[(1+a)^p-1-pa] dw.
```

The function `F_p` is convex on `[0,A]`, nonnegative, and zero at zero, so
`F_p(a)<=a F_p(A)/A`. The drift is at most
`J F_p(A)R_-^p/A`. Stop first at large likelihood levels; the multiplier
bound `1+A` controls the overshoot at those stopping times. Gronwall then
gives a uniform stopped `p`-moment bound. Taking, for example, `p=2`
proves uniform integrability and hence the mean-one martingale property.
Fatou followed by the same stopped bounds proves CLR0.1 for every `p>1`.
At `p=2`, `F_2(A)=A^2`, giving `M_2=exp(AJT)` exactly.

Under `R_T dP`, the jump compensator is `(1+a)K=K+j`. The change is
finite-rate, so its contribution to the test-function generator is the
ordinary integral `Jf`; it does not remove any part of `K`. This supplies
the actual uncapped law `Q` without requiring uniqueness of a raw martingale
problem. All null-set conventions from `P` survive because the likelihood
is strictly positive.

Now define `sigma_C` using this same source-defined likelihood functional
on the common space. The source's insistence on retaining that functional
after a cap is important: the event compared between the two laws must not
be defined from two different recomputed likelihoods.

For any stopping time `sigma_C`, the adapted indicator
`1_{t<=sigma_C}` is left-continuous and hence predictable. It includes
the jump that first crosses the threshold. Stopping the stochastic
exponential therefore changes its integrand to
`1_{t<=sigma_C}a`, and the compensator under `Q^C` is exactly

```text
K + 1_{t<=sigma_C}j.
```

After the cap, the original dynamics continue. This is different from
killing the process, terminally truncating its density, or deleting original
jumps, and the candidate consistently uses the stopped construction.

The likelihood has only nonnegative jumps, each with multiplier at most
`1+A`; its continuous finite-variation part is nonincreasing. Its jump
variation is finite on bounded intervals after localization (indeed the
finite sum of `a` and the pathwise finite likelihood supremum suffice).
A non-jump first crossing or an accumulation crossing has value `C`.
A crossing jump starts from a left limit at most `C`, so the post-jump
value is at most `(1+A)C`. Consequently

```text
0<R_(t wedge sigma_C)<=B=(1+A)C.
```

The stopped local martingale is bounded and is therefore a true mean-one
martingale. This proves CLR1.2 and the linear comparison CLR1.3. There is
no unproved normalization of a clipped terminal density.

## 4. Exceptional mass, coupling, and occupation overlap

Let `E={sigma_C<=T}` and `G=E^c`. On `G`, the two terminal densities
are literally equal. On `E`, optional sampling of the original true
martingale gives

```text
Q(E)=E_P[R_T 1_E]
    =E_P[R_(sigma_C)1_E]
    =Q^C(E)=:q_C.
```

Because `R_(sigma_C)>=C` on `E`,

```text
q_C <= C^(1-p) E_P[R_(T wedge sigma_C)^p]
    <= C^(1-p) E_P[R_T^p]
    <= C^(1-p) M_p.
```

The middle inequality is conditional Jensen plus optional sampling, not a
moment estimate under the modified law. Taking the minimum with one yields
CLR2.1; `p=2` gives CLR2.2.

The measure `Q|_G=Q^C|_G` is a common path submeasure of mass `1-q_C`.
The two residual measures both have mass `q_C`, so
`sup_A |Q(A)-Q^C(A)|<=q_C`. Equivalently, on a usual path space one can
couple by choosing the common part first and making the entire paths
identical there, with total exceptional probability at most `q_C`. No
coupling of original jump drivers or uniqueness theorem is needed for this
measure-theoretic conclusion.

For start `i`, let the path occupation kernel be

```text
L_i(omega,A)=integral_0^(tau_i(omega))
                     1_A(t(omega,r),X_r(omega)) dr.
```

It is the same kernel under the full and capped laws because their stopping
rule is pathwise common. Push their common good-path submeasure through
this kernel to obtain `gamma_i<=nu_i^Q,nu_i^C`. Its removed full-law mass
is at most `T q_C<=T zeta_p(C)`.

For positive measures `gamma_i<=alpha_i`, pointwise density algebra with
respect to any dominating measure gives

```text
||alpha_0 wedge alpha_1||-||gamma_0 wedge gamma_1||
 <= ||alpha_0-gamma_0||+||alpha_1-gamma_1||.
```

Also `nu_0^C wedge nu_1^C>=gamma_0 wedge gamma_1`. Applying these two
facts proves exactly CLR2.3, with loss `2T zeta_p(C)`. This proof is valid
for singular occupations and does not introduce a factor of two through
conflicting total-variation conventions. Separate starts and separate
predictable additions are allowed with common numerical bounds.

## 5. Linear gaps, reset sign, and both energy constants

The stopped `P` martingale for `f`, its bounded drift `|b|<=eta`, and
`0<=f<=1` give, for every bounded stopping time `theta<=T`,

```text
E_P[1-f(Z_(theta wedge tau))]<=epsilon+eta T    (high),
E_P[f(Z_(theta wedge tau))]<=epsilon+eta T      (low).
```

These are actual stopped receiving values, as required by ESO/FRE; no
arbitrary terminal representative has been substituted. Apply the bounded
terminal density to these `[0,1]` path variables and set
`delta_C=min(1,B(epsilon+eta T))`. This proves CLR3.1, including the
terminal `tau` value by taking `theta=T`.

For `j_C=1_{t<=sigma_C}j`, nonnegativity of the added mechanism gives

```text
(J_C f)^+<=J(1-f),          (J_C f)^-<=J f.
```

In the high case the first bound costs at most `JT delta_C` after time
integration. The stopped `Q^C` Dynkin formula gives

```text
E integral J_C f = E f(Z_tau)-f(Z_0)-E integral b.
```

Thus its negative part costs at most its positive part plus
`delta_C+eta T`. The low case uses the negative-part bound first and
reverses the calculation. This proves exactly

```text
E_(Q^C) integral_0^tau |J_C f| dr
 <=(2JT+1)delta_C+eta T.
```

Under the capped change of measure, the covariation correction to the
`f` martingale is precisely `J_C f`. Since `f`, `b`, and `J_C f` are
bounded on the stopped interval, that local martingale is a true bounded
martingale. The squared-test identity can then be localized; its endpoint
and finite-variation terms are bounded, while its nonnegative energy term
passes by monotone convergence. One may choose localizing times tending
to infinity, so for each path the actual exit value is eventually included.
There is no need for a second moment of the energy random variable.

The resulting identity is

```text
E integral_0^tau Gamma_C f
 = E f(Z_tau)^2-f(Z_0)^2
   -2 E integral_0^tau f(b+J_C f).
```

For a high start, `1-f(Z_0)^2<=2epsilon`; therefore the right side is
at most

```text
2epsilon+2eta T+2[(2JT+1)delta_C+eta T]
 = 2epsilon+4eta T+2(2JT+1)delta_C.
```

For a low start, `E f(Z_tau)^2<=delta_C`, and dropping the nonpositive
initial square instead gives

```text
delta_C+2eta T+2[(2JT+1)delta_C+eta T]
 = 4eta T+(4JT+3)delta_C.
```

These are exactly CLR3.3--CLR3.4. In particular the displayed constants
do not silently assume a square-integrability estimate for `integral Gamma`.

## 6. Reconstruction of the ESO overlap step and cap choice

Let `B_r` be the receiving ball and suppose the source velocities before
stopping satisfy `|v|<=R`, as required by the inherited interface. Put

```text
kappa_0=lambda_a |B_r|(R+r)^(-d-sigma)>0,
a(t,x)=average_(B_r) f(t,x,u).
```

The unchanged lower bound `K+j_C>=K` gives, pathwise even for a
history-dependent addition,

```text
Gamma_C f>=kappa_0 [W(t,x)+|a(t,x)-f(t,x,v)|^2].
```

Sum the two energy bounds; their total is at most

```text
E_sum = 2epsilon+8eta T+(8JT+5)delta_C.
```

The combined occupation integral of `|a-f|^2` is at most
`E_sum/kappa_0`. The two gap-square occupation integrals cost at most
`2T delta_C`, because the gaps lie in `[0,1]`. Hence

```text
integral (1-a)^2 dnu_high^C + integral a^2 dnu_low^C
 <= 2 E_sum/kappa_0+4T delta_C.
```

ESO's pointwise density identity
`p(1-a)^2+qa^2>=min(p,q)/2` then gives

```text
||nu_high^C wedge nu_low^C||
 <=4 E_sum/kappa_0+8T delta_C
 <=C_0[epsilon+eta T+(1+T+JT)delta_C].
```

For instance `C_0=32/kappa_0+8` suffices. Thus CLR4.1 has exactly the
claimed dependence on the lower bound and source/receiving geometry and
does not require a projected receiving density.

If a separate theorem supplies `||nu_high^Q wedge nu_low^Q||>=c_*>0`,
take `C>1` sufficiently large that
`2T exp(AJT)/C<=c_*/2`. CLR2.3 supplies capped overlap at least
`c_*/2`. Finally `delta_C<=B(epsilon+eta T)` gives precisely CLR4.2.
The choice of cap is structural only if the assumed full-reset overlap
constant and reset parameters are structural. For a fixed cap the error
is linear; the statement does not claim a bound uniform as `C` tends to
infinity or as the reset parameters diverge.

## 7. Issues and limitations

No corrective mathematical edit is needed for the frozen candidate.
The following qualifications are essential and are already present in its
statement or in the exact inherited interface:

1. The original actual law, jump compensator, stopped `f,f^2` formulas,
   and actual exit receiving values are premises. Absolute continuity of
   occupation alone would not imply the required terminal statement.
2. The source-defined likelihood and common pathwise stopping rule must
   be retained when comparing `Q` with `Q^C`. Comparing independently
   redefined cap records or different stopping rules would not prove CLR2.3.
3. Uniformity over approximants requires common `A,J,T`, lower-kernel and
   source/receiving geometry bounds, with each approximation residual
   included in `eta`. No new raw-process existence or limiting-receiver
   theorem follows from this cap argument.
4. The capped kernel contains the whole original kernel and a finite
   nonnegative addition; it is not assumed to remain increment-even.
5. The remaining full-reset overlap premise is genuinely separate.
   Bounded likelihood, near-extremal energy, and the cap do not establish it.

Subject to these explicit qualifications, the candidate's predictable-law
construction, exceptional-mass estimate, overlap loss, and linear energy
conclusions all withstand the independent reconstruction above.
