# Osgood exclusion for terminal velocity graphs

Date: 2026-10-30.
Authors: /root/scalar_defect and /root.
The conditional-terminal-event refinement was proposed by /root/scalar_defect.
The general concave-modulus scale construction and its integral identity
were proposed by /root and independently reconstructed here.
Status: complete auxiliary theorem; fresh independent audit requested.

This extends the endpoint graph result to every concave spatial modulus
omega with divergent integral of omega^(-(1+sigma)). It concerns actual
velocity graphs, not arbitrary spatial sets. The unrestricted Holder
target remains open.

## OGE0. Frozen inputs and actual-law scope

The full source read and independently audited here is LCG,
root_logarithmic_critical_velocity_graph.md,
ef0ab7fe44e1480d99df5cca0a0c91fdf15813b6.
The separate audit is scalar_audit_logarithmic_critical_graph.md,
859ec3323bc4c378221dd83a5aab8ca868651ed7.

CEG, scalar_critical_terminal_velocity_graph.md,
ecf6e60e5fc904a227ada3495850d37162c718cf, supplies the earlier critical
endpoint and the terminal filtration observation. Its independent audit
is cutoff_audit_critical_terminal_velocity_graph.md,
533a34ce3114a16084a33a1e3040d0b18e8f98b4.

Use precisely LCG1's existing actual conservative law in dimension d>=1:

    X_t=X_0+int_0^t V_s ds,
    k_s(w)|w|^(-d-sigma)dw ds is the jump compensator,
    0<lambda<=k_s(w)<=Lambda,
    k_s(w)=k_s(-w),        0<sigma<2.

Velocity has cadlag paths, no continuous martingale part, and zero
symmetric-truncation drift. The row may be predictable and depend on
all retained history. There is no moment assumption on the initial
law or on the full large-jump tail. No existence or uniqueness theorem
for arbitrary Borel martingale problems is inserted.

Write p=1+sigma. Fix a deterministic terminal time t>0 and a deterministic
unit vector e. All statements below concern the scalar graph
e dot V_t=g(X_t), for a Borel real function g.

## OGE1. A stronger scale-sequence criterion

Let omega be an increasing spatial modulus near zero. Suppose g has
the global small-distance bound

    |g(x)-g(y)|<=omega(|x-y|).

Assume deterministic sequences h_n,R_n decrease to zero, with

    0<h_n<t,
    h_(n+1)<=h_n/4,
    omega(h_n R_n)<=R_n/8,
    q_n:=h_n R_n^(-sigma)<=q_0,
    sum_n q_n=infinity.                              (OGE1.1)

Here q_0>0 is a sufficiently small structural constant. No summability
of q_n h_(n+1)/h_n is required.

Then

    P(e dot V_t=g(X_t))=0.                           (OGE1.2)

### Proof

Fix delta=1/100 and the associated cutoff eta and rare-event constant
c0 from LCG2--4. On the annulus [t-h_n,t-h_(n+1)], condition on its
starting history and define

    x_c=X_(t-h_n)+h_n V_(t-h_n),
    x_+=x_c+(h_n R_n/2)e,     x_-=x_c-(h_n R_n/2)e.

Choose the sign whose residual
e dot V_(t-h_n) +/- R_n - g(x_+/-)
has larger absolute value. The modulus premise makes that residual
at least 15R_n/16 in magnitude.

Let E_n be LCG's adapted one-jump event: exactly one jump larger than
eta R_n, its time within delta h_n of t-h_n/2,
its mark within delta R_n of the selected signed R_n e, and small
compensated martingale oscillation at most delta R_n before the
annulus endpoint. Then

    E_n belongs to F_(t-h_(n+1)),
    P(E_n|F_(t-h_n))>=c0 q_n/2.                      (OGE1.3)

For precision, the desired expected jump count is at least c0 q_n.
Subtracting the factorial moment of all larger jumps costs C q_n^2
eta^(-2sigma); subtracting the small-martingale bad event costs
C q_n eta^(2-sigma)/delta^2. Fix eta first and q_0 last to obtain
(OGE1.3). Symmetry removes the compensation drift on finite annuli.
These are estimates under the ORIGINAL actual law.

The exact free-flight calculation in LCG4 shows that, on E_n, terminal
graph membership can occur only if the remaining-future event

    B_n={sup_(t-h_(n+1)<=u<=t)
                |V_u-V_(t-h_(n+1))|>delta R_n}

occurs. The actual conditional stable maximal estimate gives

    P(B_n|F_(t-h_(n+1)))
       <=C delta^(-sigma) h_(n+1)R_n^(-sigma)
       <=(C/4)delta^(-sigma)q_n.                    (OGE1.4)

Take q_0 still smaller so the last expression is at most 1/2.

Let G={e dot V_t=g(X_t)} and define the bounded terminal-event martingale

    M_n=P(G|F_(t-h_(n+1))).

The inclusion G intersect E_n subset B_n and measurability of E_n
give the exact bound

    M_n<=1/2 on E_n, almost surely.                  (OGE1.5)

The compensator has no atom at a deterministic time, so V_t=V_(t-)
almost surely. X is continuous. Thus G is F_(t-)-measurable, up to
completion. Conditional expectation convergence gives

    M_n -> 1_G almost surely.                       (OGE1.6)

On the other hand, iterated conditioning in (OGE1.3) gives

    P(intersection_(n=N)^M E_n^c)
          <=product_(n=N)^M(1-c0 q_n/2).

The product tends to zero because sum q_n diverges. Hence E_n occurs
infinitely often almost surely, without any independence requirement.
On G, (OGE1.6) would make M_n>3/4 eventually, contradicting (OGE1.5)
at those infinitely many successes. Therefore P(G)=0.

The future errors are paid CONDITIONALLY on each already successful
stage. They are not summed as unconditional error probabilities.
This is the difference from LCG7's earlier sufficient criterion.

## OGE2. The concave Osgood theorem

Let omega:[0,r_0]->[0,infinity) be continuous, nondecreasing and
concave, with

    omega(0)=0,
    omega(r)>0 for r>0,
    int_0^(r_0) dr/[omega(r)]^p=infinity,
    p=1+sigma.                                      (OGE2.1)

Suppose g has spatial modulus at most omega for distances at most r_0.
Then (OGE1.2) holds.

Multiplying omega by any finite positive constant preserves the
divergence condition. More regular graphs can therefore be treated
with any convenient larger admissible modulus. Concavity is an
explicit hypothesis of this theorem; an arbitrary continuous modulus
is not replaced by a concave majorant without checking (OGE2.1).

We prove the theorem by constructing the exact sequences in OGE1.

## OGE3. The Lipschitz case

For a concave omega vanishing at zero, omega(r)/r is nonincreasing
as r increases, so its limit as r decreases to zero exists in (0,infinity].
If that limit is finite, say L, then omega(r)<=Lr near zero.

Choose fixed theta=1/4, h_n=h_* theta^n, and

    R_n=A h_n^(1/sigma).

Then q_n=A^(-sigma) is a small positive constant for sufficiently
large A, and

    omega(h_n R_n)/R_n<=L h_n ->0.

After discarding finitely many initial scales, all conditions of
(OGE1.1) hold. This proves the theorem in this case.

## OGE4. Natural scales when omega(r)/r tends to infinity

Assume now omega(ell)/ell tends to infinity at zero. Fix a constant
C_*>8, to be enlarged if necessary, and define

    h(ell)=ell/[C_* omega(ell)],
    R(h(ell))=C_* omega(ell).                        (OGE4.1)

Concavity makes h nondecreasing and continuous, with h(ell)->0.
It is in fact strictly increasing in this non-Lipschitz case. If
omega(r)/r were constant on an interval, concavity and omega(0)=0
would force omega to be linear from zero through that interval,
contradicting the infinite ratio at zero. Equivalently, the concave
slope inequality is strict relative to the origin whenever its
finite derivative exists in this case.

Thus h has an inverse on a sufficiently small interval. The function
R(h) is nondecreasing and tends to zero. Its natural trial parameter is

    q_nat(h(ell))
       =h(ell)/[R(h(ell))]^sigma
       =ell/[C_*^p omega(ell)^p].                   (OGE4.2)

It need not be monotone and need not be small. Enforce the smallness
needed in OGE1 by setting

    R_bar(h)=max{R(h),(h/q_0)^(1/sigma)},
    q(h)=h/[R_bar(h)]^sigma=min{q_nat(h),q_0}.         (OGE4.3)

R_bar is nondecreasing and tends to zero. The ratio omega(z)/z is
nonincreasing by concavity. Since h R_bar(h)>=h R(h)=ell, it follows,
once the arguments are inside the admitted modulus range, that

    omega(h R_bar(h))/R_bar(h)
       =h omega(h R_bar(h))/(h R_bar(h))
       <=h omega(ell)/ell=1/C_*<1/8.                (OGE4.4)

Increasing the velocity scale to clip q therefore IMPROVES the
modulus inequality. This direction of monotonicity is essential.

## OGE5. Divergence survives the clipping and the change of scales

We claim

    int_0^(h_0) q(h) dh/h=infinity                   (OGE5.1)

for every sufficiently small h_0>0.

Suppose instead that this integral is finite. Then q_nat(h)->0 as
h decreases to zero. To prove this, if q_nat(h_j)>=epsilon>0 along
a sequence h_j->0, monotonicity of R gives, for h in [h_j/2,h_j],

    q_nat(h)=h/R(h)^sigma
         >=(h_j/2)/R(h_j)^sigma>=epsilon/2.

Hence q(h)>=min(epsilon/2,q_0) on each such interval. Select a
subsequence of disjoint intervals; each contributes the same fixed
positive amount to the logarithmic integral, a contradiction.

Thus q_nat is eventually below q_0 and the clipping becomes inactive.
In particular

    F(ell):=ell/omega(ell)^p
                =C_*^p q_nat(h(ell)) ->0.            (OGE5.2)

Concavity makes omega locally absolutely continuous on (0,r_0), with
0<=ell omega'(ell)/omega(ell)<=1 almost everywhere. The same local
absolute continuity holds for h and log h. For epsilon<ell_0,
ordinary monotone change of variables gives

    C_*^p int_(h(epsilon))^(h(ell_0)) q_nat(h) dh/h
       =int_epsilon^(ell_0)
           [1-ell omega'(ell)/omega(ell)]
                                     d ell/omega(ell)^p.       (OGE5.3)

One can first use positive lower endpoints. The map h is strictly
increasing and absolutely continuous there; its derivative is positive
almost everywhere in the present case. No endpoint substitution at
zero is made before passing to a limit.

The elementary identity

    [1-ell omega'/omega]omega^(-p)
       =[(p-1)/p]omega^(-p)+F'(ell)/p                 (OGE5.4)

now implies

    C_*^p int_(h(epsilon))^(h(ell_0)) q_nat(h) dh/h
       =[(p-1)/p]int_epsilon^(ell_0)d ell/omega(ell)^p
                              +[F(ell_0)-F(epsilon)]/p.

The left side stays bounded under the contrary assumption, whereas
F(epsilon)->0 by (OGE5.2). Since p>1, this forces the Osgood integral
to be finite, contradicting (OGE2.1). This proves (OGE5.1).

No unproved monotonicity of q_nat is used. The auxiliary contradiction
is needed precisely because the boundary term F(epsilon) can otherwise
cancel an infinite integral in (OGE5.4).

## OGE6. Geometric time annuli give the required divergent trial series

Choose h_*<min(t/2,h_0), put theta=1/4, and set

    h_n=h_* theta^n,
    R_n=R_bar(h_n),
    q_n=q(h_n).

These sequences tend to zero in their time and velocity scales.
Their spatial scales h_n R_n also tend to zero. The modulus inequality
and q_n<=q_0 hold by (OGE4.3)--(OGE4.4).

For h in [h_(n+1),h_n], monotonicity of R_bar yields

    q(h)=h/R_bar(h)^sigma
       <=h_n/R_bar(h_(n+1))^sigma
       =theta^(-1)q_(n+1).

Therefore

    int_(h_(n+1))^(h_n) q(h) dh/h
       <=theta^(-1)log(1/theta)q_(n+1).

The divergence in (OGE5.1) forces sum q_n=infinity. All conditions
of OGE1 now hold. This proves the concave Osgood theorem.

## OGE7. Explicit iterated-log endpoint families

For sufficiently small r, define

    L_1(r)=log(1/r),        L_(j+1)(r)=log L_j(r),

with the small-distance range chosen so all finitely many logarithms
are positive and large. Every finite family

    omega(r)=H r^(1/p) product_(j=1)^m L_j(r)^(beta_j),
    beta_j>=0,                                          (OGE7.1)

is increasing and concave on a sufficiently small interval. To check
this directly, its logarithmic derivative tends to 1/p, and the
coefficient of omega(r)/r^2 in its second derivative tends to
(1/p)(1/p-1)<0.

The Osgood integral becomes, after the first logarithmic substitution,

    H^(-p) int^infinity
       du/[u^(p beta_1)(log u)^(p beta_2)
                      ... (log_(m-1)u)^(p beta_m)].       (OGE7.2)

It diverges if the first exponent p beta_j unequal to one is less
than one, or if all the finitely many exponents equal one. These are
the usual elementary iterated logarithmic integral tests, obtained by
successive substitutions whenever an exponent is exactly one.

In particular, for EVERY fixed finite m, the graph modulus

    H [r L_1(r)L_2(r)...L_m(r)]^(1/(1+sigma))          (OGE7.3)

has zero terminal graph mass. The case m=1 is LCG's upper endpoint.
The cases m>=2 are strictly weaker spatial moduli admitted by the new
conditional-terminal-event argument.

Convergence of (OGE7.2) means that THIS sufficient theorem does not
apply. It is not a counterexample or a sharpness claim for the actual
process class.

## OGE8. Local moduli, Borel time dependence, and target scope

A local version follows exactly as in LCG6. On a fixed compact ball,
multiply g by a smooth cutoff supported in a slightly larger ball and
extend by zero. The new modulus is bounded by a finite multiple of
omega(r)+r. For a nontrivial concave omega on [0,r_0],

    omega(r)>= [omega(r_0)/r_0]r,

so omega(r)+r is bounded by a fixed multiple of omega(r). It remains
concave after the addition, and the divergence in (OGE2.1) is retained.
Apply the global theorem and exhaust space.

This is done at each fixed deterministic terminal time. A jointly
Borel graph g(t,x) may have different admissible local moduli and
constants at different times. When the hypothesis holds for almost
every t, Tonelli gives zero graph occupation. No measurable choice
of the auxiliary scales across different terminal times is needed.

The theorem also applies to countable unions of admissible graphs.
It excludes a monokinetic singular component only if that component's
velocity map has a legitimate countable cover of this kind. PSH
currently supplies an arbitrary Borel map, not such a modulus or cover.
The new argument does not establish uniform recent-age compression,
an ordinary spatial density, immutable-tag communication, or the full
classical Holder target.

The supported conclusion is the actual-law zero-graph theorem under
the explicit concave Osgood condition (OGE2.1).

