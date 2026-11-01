# Future-clock label information carried only by the bounded birth remainder

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: elementary auxiliary inequality and scoped application; self-checked.
This supports a moving-future-clock investigation. It does not derive
the complete moving-clock entropy equation, and it does not pay its
Poisson survival, endpoint-update, or clock-dependent heat terms.

## FLG1. An observation-level inequality

Let pi be a probability label law. Let m and a be nonnegative densities
independent of the label, let rho be another density with m>=rho, and let

    n_omega=a+b_omega,       0<=b_omega<=K rho,
    b_bar=integral b_omega dpi,       n_bar=a+b_bar.

Zero-density points are interpreted by continuous perspective limits.
In the abstract statement, entropy gaps mean the integral of the
nonnegative pointwise Jensen gap. Differences of integrated potentials
are literal when those potentials are finite; the capped actual-law
application below has that finiteness.
For 1<p<=2, joint convexity and the uniform smoothness inequality for
x^p give

    0<=integral pi(domega) integral n_omega^p m^(1-p)
                         -integral n_bar^p m^(1-p)
                     <=C_p K^p mass(rho).              (FLG1)

Indeed, with y=n_bar and x=n_omega,

    x^p<=y^p+p y^(p-1)(x-y)+C_p|x-y|^p.

The linear term averages to zero. Since
`|b_omega-b_bar|<=K rho` and `rho^p m^(1-p)<=rho`, integration proves
FLG1. The constant may be taken uniform on any compact p-subinterval
of (1,2]. No positive lower bound for a or for n_bar is required.

The logarithmic perspective has the sharper form

    0<=integral pi(domega) integral n_omega log(n_omega/m)
                         -integral n_bar log(n_bar/m)
                     <=(K/euler) mass(rho).            (FLG2)

Pointwise the denominator's linear term cancels. For a random variable
B in [0,L], the Jensen gap of phi(x)=x log x decreases when a common
nonnegative shift a is added: for a>0 its derivative is

    E log(a+B)-log(a+E B)<=0.

At a=0, `E B log B<=(E B)log L`, so the gap is at most
`(E B)log[L/(E B)]<=L/euler`. Approximation covers zeros and proves
FLG2 with L=K rho pointwise. Thus there is no extra logarithm of K.

These bounds persist under ANY fixed common probability observation,
because the measure order b_omega<=K rho and label independence of a,m
are preserved by that observation. In particular the constants are
independent of a spatial smoothing width.

## FLG2. Scoped application to a future non-A clock

Suppose a causal construction uses an exogenous non-A Poisson clock
independent of the finite A channel. At current time s, reveal only the
future non-A clock in (s,t]. It is independent of the current physical
history F_s. Use the fixed product observation gamma_e^x p_R^v, with
ZERO future Gaussian temperature.

The old fixed-terminal weight is

    G_s^t=2-gamma W_s,       gamma=exp(-lambda_A(t-s)/2).

It is independent of the future clock label conditional on F_s. The
recent fixed-terminal Doob projection has the form

    B_s^t=eta Z_h(s)+R_s^t(omega),
    eta=exp(-(t-s)/h),
    0<=R_s^t(omega)<=K=a_max(1-eta).

After averaging the current physical history and applying the FIXED
common observation, m and a=eta times the physical recent observation
are label-independent, m>=rho, and the remainder satisfies
`0<=b_omega<=K rho`. FLG1--2 therefore apply on that same actual law.

In particular, for lag epsilon<=h,

    logarithmic label gap / epsilon <=C/h,
    power-p label gap / epsilon <=C_p epsilon^(p-1)h^(-p). (FLG3)

The latter tends to zero at fixed h. Both are uniform in the spatial
observation width. They concern the difference between a labeled
entropy and the entropy after forgetting this future label; they do
not identify the corresponding nonlinear spatial currents.

For the TCP two-channel population, sum the two explicit old weights
and bounded future remainders. The old lower bound becomes m>=2rho,
and K is the sum of the two remainder caps. The same proof applies.

## FLG3. Exact limitations

The future-clock label changes with s. Deriving its entropy evolution
requires the actual Poisson survival/no-event changes, the endpoint
update at a removed clock atom, and all terminal-source terms. FLG
alone does not compute or bound those signed terms separately.

If the observation itself contains the clock-dependent future Gaussian
Gram matrix, the observed old density m generally depends on the label.
Then the hypotheses of FLG1--2 fail. Its separate heat-observation loss
is exactly the unpaid PWH edge; it cannot be charged to K by this lemma.

At zero temperature, FLG bounds an actual information discrepancy due
to the bounded future-birth remainder. It does not change ZTD's
discounted-entropy coefficient one. A strict current estimate or an
independent useful sign in the complete moving-clock equation is still
required for the original problem.
