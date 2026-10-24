# Physical-time entropy cancellation for the Bessel flux

**Status: auxiliary written derivations, self-checked; independent audit pending.** Work resumed in the authorized 2026-10-24 six-hour window starting at 16:40:33 UTC. The exact target remains unresolved. This note preserves the special Bessel flux and distinguishes the proved additive-reference cancellation from the unproved state-dependent extension.

Relevant frozen dependencies were read and hashes checked: `bessel_potential_bridge.md` (`ec1a7315d199f68aac831d57d81caf6d6eebdcc7`), `projected_potential_bridge.md` (`97f18f53ff0425574eb01974ecea36dc177a4be7`), `posterior_flux_probe.md` (`26cb7e2ec49db412fa3fbc9bc643ca8f4e638fbf`), and `scalar_entropy.md` (`b38f928464bd6784d3904bd2f47507a0cd29cb7c`). The research procedure remains `64805277286a091ae28f0cbea6b485e5fb8ce8d3`.

Throughout, d=1, `1<sigma<2`, `beta=2-sigma`, `J=J_beta=(1-partial_vv)^(-beta/2)`, and `R=(1-partial_vv)^(-1)`. The entropy is `H(r)=int Psi(r)`, `Psi(r)=(1+r)log(1+r)`. The triangular positive convolution S_h is SE4 with exponent sigma and `c=lambda/2`; its density has `||S_h||_(1 to infinity)<=C h^(-N)`, `N=1+2/sigma`. Its positive auxiliary physical generator is `M_h=(c/h)int_0^h A_r dr`. The underlying vertical full stable generator is A_0.

## BFA1 — A complete signed-flux bound for additive laws, including killing

Suppose mu_t is a subprobability forward law with initial mass at most one satisfying

\[
 T\mu=L_t\mu+\mathcal S,
 \qquad T=\partial_t+v\partial_x,
 \tag{BFA1.1}
\]

where L_t is an even translation-invariant velocity jump generator with coefficient k(t,w) in [lambda,Lambda], relative to `|w|^(-1-sigma)dw`. Dependence on time and jump size is arbitrary measurable. The signed source S has finite total variation on the physical time interval, including any endpoint atoms. In particular, actual additive processes stopped at their own exit or a fixed horizon have this form, with S equal to their full stopping-state measure with a minus sign, as in PP3.

Define

\[
 r_h=S_h\mu,\qquad p_h=Jr_h,
 \qquad D_h=\mathscr H(r_h)-\mathscr H(p_h).
 \tag{BFA1.2}
\]

Since J is probability convolution and Psi is convex, Jensen gives `D_h>=0`. Both densities have mass at most one and are bounded by `C h^(-N)`, so

\[
 0\leq D_h\leq\mathscr H(r_h)
 \leq 1+\log(1+C h^{-N}).
 \tag{BFA1.3}
\]

The triangular commutator and translation invariance yield

\[
 Tr_h=\mathcal L_{t,h}r_h+S_h\mathcal S,
 \qquad
 \mathcal L_{t,h}=L_t-cA_0+M_h.
 \tag{BFA1.4}
\]

Every term in the Levy measure of L_t-cA_0 is nonnegative. Thus L_(t,h) is a symmetric translation-invariant Markov generator on phase space. It commutes with J. The exact Bessel transport commutator gives

\[
 Tp_h=\mathcal L_{t,h}p_h
       -\beta\partial_x\partial_v Rp_h+JS_h\mathcal S.
 \tag{BFA1.5}
\]

Let E_L denote the entropy dissipation of a symmetric jump generator L, with the same normalization as SE13. A crucial contraction is

\[
 E_L(Jr)\leq E_L(r).
 \tag{BFA1.6}
\]

To verify it directly, the pair integrand is

\[
 \Gamma(a,b)=(a-b)\log\frac{1+a}{1+b},\qquad a,b\geq0.
\]

It is jointly convex. Indeed, with u=1+a and v=1+b, its Hessian is

\[
 \frac{u+v}{u^2v^2}
 \begin{pmatrix}v^2&-uv\\-uv&u^2\end{pmatrix},
\]

which is positive semidefinite. Apply Jensen to the simultaneous J-convolution of the two endpoint densities, integrate over the base and jump measure, and use translation invariance. This proves BFA1.6 also when the jump directions are sheared, as in M_h.

At absolutely continuous physical times, define the exact signed Bessel flux

\[
 I_h(t)=\beta\int
       \partial_v(Rp_h)\,\partial_x\log(1+p_h)\,dx\,dv.
 \tag{BFA1.7}
\]

The two entropy chain rules from BFA1.4–BFA1.5 give, before the source terms,

\[
 \partial_tD_h
 =-\{E_{\mathcal L_{t,h}}(r_h)
             -E_{\mathcal L_{t,h}}(p_h)\}-I_h(t)
 \leq-I_h(t).
 \tag{BFA1.8}
\]

This is a physical-time cancellation; no instantaneous bound on I_h in terms of the entropy of p_h is asserted.

The finite signed source is handled in the same characteristic L1-BV sense as PP5. On the bounded density range in BFA1.3, the entropy functional has Lipschitz constant at most `C(1+|log h|)` in L1. Apply this separately to r_h and p_h. Both S_h and J contract total variation. Therefore the entire source contribution to the entropy-gap increment over the interval is bounded in absolute value by

\[
 C(1+|\log h|)\|\mathcal S\|_{\rm TV}.
 \tag{BFA1.9}
\]

This includes time atoms and continuous singular parts and requires no choice of a density representative at a source atom. All smooth-in-phase terms have the L1 characteristic chain rule at each fixed h>0, as in SE9 and PP5.

Integrate BFA1.8 in physical time, include BFA1.9, and discard the nonnegative terminal gap D_h(T). Integrating h from epsilon to one gives the proved bound

\[
 \boxed{\quad
 \int_0^T\!\int_\varepsilon^1 I_h(t)\,dh\,dt
 \leq C(d=1,\sigma,\lambda,\Lambda)
                (1+\|\mathcal S\|_{\rm TV}),
 \qquad 0<\varepsilon<1.
 \quad}
 \tag{BFA1.10}
\]

Here the initial term is bounded by the integrable logarithmic estimate BFA1.3, even for an initial point mass. The constant has no microscopic-cutoff or initial-point dependence. For a killed additive law, `||S||TV<=1`, including its terminal-horizon atom. The argument uses only positivity and unit mass of J in the dissipation contraction; the special Bessel identity identifies its transport defect with the desired BP3 flux.

BFA1.10 is a genuine positive instance of PP5's signed criterion. It does not cover a general state-dependent kernel. The underlying additive-reference Holder class is already covered elsewhere in the repository; the new point here is the exact entropy-gap cancellation and its compatibility with killing.

## BFA2 — The exact signed state-dependent collision defect

Now let mu be an actual killed cutoff law for a general admissible even kernel k(t,x,v,w), with the same stable bounds. Put `k_rem=k-c`, which is nonnegative, and write L_rem for its base-dependent velocity generator. The triangular commutator gives

\[
 Tr_h=S_hL_{\rm rem}^*\mu+M_hr_h+S_h\mathcal S,
 \tag{BFA2.1}
\]

where S is the stopping-state source. Define

\[
 U_h=\Psi'(r_h)-J\Psi'(p_h),
 \qquad
 C_h=\langle U_h,S_hL_{\rm rem}^*\mu\rangle.
 \tag{BFA2.2}
\]

For each h>0 this pairing is well-defined. The smoothed collision term is L1, because small jumps are estimated by the L1 second derivatives of the S_h kernel, large jumps by its L1 norm, and mu has mass at most one. U_h is bounded by `C(1+|log h|)`; its constant terms cancel.

The same entropy subtraction now yields the exact identity at ordinary physical times,

\[
 I_h
 =-\partial_tD_h+C_h
   -\{E_{M_h}(r_h)-E_{M_h}(p_h)\}
   +\text{source-gap contribution}.
 \tag{BFA2.3}
\]

The displayed dissipation gap is nonnegative by BFA1.6. Equivalently the collision defect can be written directly in terms of the original law:

\[
 C_h=\int\mu(dz)\int k_{\rm rem}(z,w)
       [S_hU_h(z+(0,w))-S_hU_h(z)]\nu(dw).
 \tag{BFA2.4}
\]

The symmetric second-difference interpretation is used at the origin. If k_rem is additive, BFA2.2 is exactly the negative dissipation gap in BFA1, hence nonpositive. For a general coefficient no sign has been proved.

In particular, a sufficient new route would control the **combined signed expression**

\[
 \int_0^T\!\int_\varepsilon^1 C_h(t)\,dh\,dt
       -\int_\varepsilon^1 D_h(T)\,dh
\]

by a structural constant, or by a strict fraction of the target entropy plus a constant, while retaining any helpful M_h dissipation. It would be unnecessarily stronger to demand a uniform bound on the absolute value of C_h. Known velocity-only concentration can make the gap D_h large, but that fact alone does not decide this signed expression: collision creation of the gap and its terminal value can cancel.

For comparison with BP2, after its finite-rate tail replacement write the total positive collision potential as `N=(a/beta)Jmu`. Then, with

\[
 a_h=\frac{S_h(aJ\mu)}{p_h},
\]

the **total** collision contribution to the entropy-gap derivative has the exact form

\[
 \frac1\beta\int a_hp_h\,\partial_v^2
    [\log(1+r_h)-J\log(1+p_h)]\,dx\,dv,
 \tag{BFA2.5}
\]

up to the explicitly finite signed tail source. This is a scalar bounded coefficient, but its pairing involves r_h as well as p_h; no posterior-variance estimate for BFA2.5 has been established. The subtracted baseline in C_h must also be retained when switching between BFA2.2 and BFA2.5.

## BFA3 — A retained-energy bound for rough scalar coefficients and their actual cutoffs

The signed-flux bound can also be proved for genuine base-dependent scalar kernels, including the constant-small-jump cutoffs needed in CB7. This gives a second positive benchmark. It uses the original scalar entropy estimate with its nonnegative terms retained, rather than claiming a pointwise collision-gap inequality.

Fix a Borel scalar `a(t,x,v) in [lambda,Lambda]` and delta>=0. Consider the coefficient

\[
 k_\delta(z,w)=\lambda
       +(a(z)-\lambda)1_{\{|w|\geq\delta\}}.
 \tag{BFA3.1}
\]

For delta>0 this is exactly an explicit finite-perturbation process, with additive lambda-stable small jumps. The delta=0 statement is an a priori assertion for any existing scalar weak law. Let mu be its killed law or more generally a subprobability solution with finite signed source S as above. Set

\[
 A_\delta f=\int_{|w|\geq\delta}
                 [f(v+w)-f(v)]\nu(dw),
 \qquad m=\lambda-c=\lambda/2,
 \qquad B=\Lambda-\lambda.
\]

At delta=0 use the symmetric principal-value interpretation. For the same r_h=S_hmu and p_h=Jr_h, put

\[
 b_h=\frac{S_h[(a-\lambda)\mu]}{r_h},
 \qquad
 \widetilde b_h=\frac{S_hJ[(a-\lambda)\mu]}{p_h}.
 \tag{BFA3.2}
\]

Both posterior coefficients lie in [0,B]. Their numerator and denominator evolve under the same auxiliary B_h flow. Thus each has a bounded variance budget, exactly as in SE12, including for subprobability laws:

\[
 \int_\varepsilon^1 F_{B_h}(r_h,b_h)\,dh\leq B^2,
 \qquad
 \int_\varepsilon^1 F_{B_h}(p_h,\widetilde b_h)\,dh\leq B^2.
 \tag{BFA3.3}
\]

The lower coefficient bound for b_h is not needed: the separate mA_0 term supplies coercivity. Specifically the exact smoothed equations are

\[
 Tr_h=mA_0r_h+A_\delta(b_hr_h)+M_hr_h+S_h\mathcal S,
 \tag{BFA3.4}
\]

\[
 Tp_h=mA_0p_h+A_\delta(\widetilde b_hp_h)+M_hp_h
             -\beta\partial_x\partial_v Rp_h+JS_h\mathcal S.
 \tag{BFA3.5}
\]

For a symmetric generator A write

\[
 E_A(p,bp)=\tfrac12\iint
       [b'p'-bp][\log(1+p')-\log(1+p)]\,\nu_A(d\ell)\,dz,
\]

and N_A for its minimum-density-weighted squared coefficient-increment integral. The same elementary Young inequality as SE10, now using the separate number m>0, gives for `0<=b<=B`

\[
 -\frac m2 E_A(p)-\frac1{4m}N_A(p,b)
 \leq E_A(p,bp)
 \leq (B+\tfrac m2)E_A(p)+\frac1{4m}N_A(p,b).
 \tag{BFA3.6}
\]

For example, when p'>=p, expand `b'p'-bp=b'(p'-p)+(b'-b)p`, retain the nonnegative first term for the lower bound, and bound it by B times the density increment for the upper bound. Young's inequality and `p^2 delta(log(1+p))/delta p<=p` give the error with the smaller density. The opposite ordering is symmetric.

Since the jump measure of A_delta is bounded by that of A_0,

\[
 E_{A_\delta}(p)\leq E_{A_0}(p),\qquad
 N_{A_\delta}(p,b)\leq N_{A_0}(p,b)
 \leq C(\sigma,c)F_{B_h}(p,b),
 \tag{BFA3.7}
\]

where the last step is the exact two-edge inequality SE11. Combining BFA3.3–BFA3.7 with the physical entropy equation for r_h, and keeping the terminal entropy and both coercive dissipations, gives

\[
 \int_\varepsilon^1\mathscr H(r_h(T))\,dh
 +\int_0^T\!\int_\varepsilon^1
       \left[\frac m2 E_{A_0}(r_h)+E_{M_h}(r_h)\right]dh\,dt
 \leq C(1+T+\|\mathcal S\|_{\rm TV}).
 \tag{BFA3.8}
\]

The initial entropy is integrated in h and bounded logarithmically; the source is handled by the same BV logarithmic estimate as BFA1.9. This is precisely the retained-energy part of the scalar proof, and it is uniform in delta despite BFA3.1 having two radial cells.

The physical entropy identity for p_h instead reads

\[
 I_h=\partial_t\mathscr H(p_h)
       +mE_{A_0}(p_h)
       +E_{A_\delta}(p_h,\widetilde b_hp_h)
       +E_{M_h}(p_h)-\text{source contribution}.
 \tag{BFA3.9}
\]

Use the upper bound in BFA3.6 and the second posterior budget in BFA3.3. Jensen gives

\[
 \mathscr H(p_h(T))\leq\mathscr H(r_h(T)),\qquad
 E_{A_0}(p_h)\leq E_{A_0}(r_h),\qquad
 E_{M_h}(p_h)\leq E_{M_h}(r_h).
\]

After integrating BFA3.9, discard the negative initial entropy and apply BFA3.8. This proves

\[
 \boxed{\quad
 \int_0^T\!\int_\varepsilon^1 I_h(t)\,dh\,dt
 \leq C(\sigma,\lambda,\Lambda)
                     (1+T+\|\mathcal S\|_{\rm TV}),
 \quad}
 \tag{BFA3.10}
\]

uniformly in both epsilon and the microscopic cutoff delta. This includes actual stopped scalar cutoff laws from every initial point. It is not a circular use of the desired flux bound: BFA3.8 is obtained for the original density smoothing r_h, before any Bessel commutator appears.

The same retained-energy method extends to any already controlled finite or summable increment-profile expansion, with its existing complexity dependence. In the unrestricted radial class, the required original r_h retained-energy estimate is precisely not available; the checked forward concentration examples rule out a general uniform joint-entropy estimate for r_h. That obstruction does not decide the more carefully signed BFA2 expression.

## Current analytic obligation

BFA1 proves the desired physical-time cancellation in the additive class, even with killing. BFA2 isolates the remaining signed, base-dependent collision defect without discarding the terminal entropy gap. The full-class question is whether actual positive-potential structure controls that combination, especially when beta approaches zero at fixed unrestricted ellipticity contrast. Neither the O(beta) posterior flux mass nor an arbitrary-prior estimate discharges it.
