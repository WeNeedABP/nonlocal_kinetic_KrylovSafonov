# Old terminal-flag changes have a paid two-sided heat cost

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: written auxiliary proof; independent audit requested.
This complements FSH's positive future-source addition estimate.

## OFH1. Perturb the reference measure while keeping numerator fixed

Let raw positive measures mu,nu,rho satisfy

    0<=nu<=C mu, 0<=rho<=k mu, 0<k<=1/2,

with C finite. Observe all through the same noise O. Set

    m=mu*O, a=(mu+nu)*O=m f, b=rho*O=m u.

Then `1<=f<=1+C`, `0<=u<=k`. Assume the common observation obeys
FSH1 in heat direction e with coefficient eta. Write L_q(p,v) for
logarithmic heat loss as in FSH. The reference-only change satisfies

    |L_q(m+b,a)-L_q(m,a)|
       <=mass(mu)[(1+C)k^2/2+Ck] min(1,q eta/4).        (OFH1)

The constants depend on C only as displayed; no moment or density
of the raw measures is used.

## OFH2. Conditional covariance identity

Under the heat transition from observed prior m, write
`f_q=a_q/m_q`, `u_q=b_q/m_q`. Direct relative-entropy subtraction gives

    Delta_q:=L_q(m+b,a)-L_q(m,a)
       =-integral a log(1+u)+integral a_q log(1+u_q).

Condition on the heat output Y, and let E_Y denote the corresponding
posterior expectation under m. Then exactly

    Delta_q=integral m_q {
       f_q[log(1+u_q)-E_Y log(1+u)]
                       -Cov_Y(f,log(1+u))}.            (OFH2)

The logarithm's concavity and the bound on its second derivative
on `[0,k]` give

    0<=log(1+u_q)-E_Y log(1+u)<=Var_Y(u)/2.

Since log(1+u) is one-Lipschitz there,
`Var_Y(log(1+u))<=Var_Y(u)`. Conditional Cauchy--Schwarz and then
Cauchy--Schwarz over Y therefore yield

    |Delta_q|<=(1+C)L_(q,quad)(m,u)/2
                   +sqrt[L_(q,quad)(m,f)L_(q,quad)(m,u)]. (OFH3)

Here `L_(q,quad)(m,v)=integral m v^2-integral m_q v_q^2`.
These are genuine heat losses of the same posterior weights.

Apply OFE1 to their raw labels: u comes from rho/mu in `[0,k]`,
and f-1 comes from nu/mu in `[0,C]`. Heat loss is bounded by direct
shift energy, and affine shifts do not change quadratic heat loss.
Consequently, with `S_q=min(1,q eta/4)`,

    L_(q,quad)(m,u)<=k^2 mass(mu)S_q,
    L_(q,quad)(m,f)<=C^2 mass(mu)S_q.

Substitution proves OFH1.

## OFH3. Change both old and augmented measures

The regularized entropy of `(m,n)` is logarithmic entropy of
`(m,m+n)` up to an affine mass. Changing the old measure by b thus
changes both reference and augmented numerator. Split its heat-loss
difference as

    L_q(m+b,a+b)-L_q(m,a)
       =[L_q(m+b,a+b)-L_q(m+b,a)]
                               +[L_q(m+b,a)-L_q(m,a)].

The second bracket is OFH1. The first is paid by the FSH mixing
proof with reference m+b, main numerator a, and addition b. Its
proof only needs the two dominations `rho<=k(mu+rho)` and
`rho<=k(mu+nu)`, both true here; it does not need the main numerator
to exceed the new reference. All relative entropies remain finite
because their ratios stay in fixed positive or bounded intervals.

Thus a convenient combined bound is

    |L_q(m+b,a+b)-L_q(m,a)|
       <=4k(1+C)[mass(mu)+mass(mu+nu+rho)]min(1,q eta),   (OFH4)

and full stable integration gives

    integral_0^infinity |Delta L_q|dq/q^(1+alpha)
      <=4k(1+C)[mass(mu)+mass(mu+nu+rho)]
                                     eta^alpha/[alpha(1-alpha)]. (OFH5)

The numerical constant is intentionally loose. The comparison is
again for one common pair and one common observation, not a collection
of unrelated q-Palm input pairs.

## OFH4. The actual terminal old flag

In the actual finite-A construction, at current time s and terminal
time s+ell the old flags are

    G_s=2-W_s,
    G_s^(s+ell)=2-gamma_ell W_s,
    gamma_ell=exp(-lambda_A ell/2).

Their difference is nonnegative and bounded by

    (1-gamma_ell)W_s<=k_ell G_s,
    k_ell=1-gamma_ell<=lambda_A ell/2.

Keep the dominant recent weight `exp(-ell/h)Z_h(s)` unchanged.
Its ratio to G_s is at most 1/h, so C=1/h in OFH5. Under a future
Gaussian clock observation satisfying FSH9,
`E eta^alpha<=C/ell` for current and terminal directions. Uniform
conditional masses then give, whenever k_ell<=1/2 and h<=1,

    E integral_0^infinity |Delta L_q|dq/q^(1+alpha)
          <=C k_ell(1+1/h)/ell<=C/h.                   (OFH6)

This bound is independent of the added spatial blur. Combined with
FSH10, it permits removal of BOTH the bounded future-birth numerator
remainder and the old terminal-flag change from each of the two
heat losses in TTH6, at an O(1/h) cost, provided the stated future
inverse Gram estimate applies.

After these replacements the dominant raw pair is the physical
current old/recent pair `(G_s,exp(-ell/h)Z_h(s))`. Its weights and
state depend only on past history, so in the causal construction
that raw pair is independent of the future non-A clock. This is
an exact scope improvement for the heat terms; it is not a claim
that their tilted/current-direction difference is now bounded.

The remaining current q-atom response changes future weights in a
q-dependent manner and is not a common addition covered by OFH or
FSH. The off-diagonal terminal source-value terms also retain their
own signs and histories. These obligations are not removed by the
static heat-loss perturbation estimates.

