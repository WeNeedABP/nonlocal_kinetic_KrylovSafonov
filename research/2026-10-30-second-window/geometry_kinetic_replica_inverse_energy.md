# A kinetic inverse-energy estimate for the common-clock replicas

Date: 2026-10-30. Author: `/root/clock_replica_regularization`.
Status: complete finite-clock-cutoff calculation, with a qualified
same-law/weak-limit extension. This is a phase-space nonconcentration
estimate. It does not establish spatial uniform integrability.

The only stochastic input is the frozen-jump bridge from
`root_all_dimensional_gaussian_tilt_clock.md` (GTC, Git blob
`86fa7af3b306a4043b5df81885b1d35ffba045de`). At a common mark q, the
projected replica velocity has a continuous mean-zero martingale
interpolation whose covariance lies between `l^2 q I` and `L^2 q I` on
the mean-zero replica subspace. Positions stay fixed during this
auxiliary interpolation. Between actual jumps the kinetic drift is
retained exactly.

## KRE1. Statement and the smooth kinetic potential

Let N particles in velocity dimension d use the GTC joint finite-clock
kernel, keeping marks q>=delta. Put

    n=d(N-1),       k=1+sigma,       0<sigma<2,
    Y=P(X_1,...,X_N),             U=P(V_1,...,V_N),

where P is the orthogonal projection removing the replica mean. Choose
beta>0 such that

    n l^2 >= 2(beta+2k)L^2.                              (KRE1)

There is a positive constant c_v depending only on beta, k, l, L and
the stable clock normalization, independent of n, epsilon, delta and
the actual frozen rows, such that the following holds. Choose a>0 with

    beta sqrt(a)/k <= (c_v/2)n^(sigma/2).                 (KRE2)

Define

    H_epsilon(Y,U)=epsilon^(2k)+|U|^(2k)+a|Y|^2,
    R_epsilon=H_epsilon^(1/(2k)),
    F_epsilon=R_epsilon^(-beta).

If epsilon^2>=n delta, then the full kinetic generator obeys

    (U.grad_Y + L_joint^delta)F_epsilon
       <=-(c_v/2)n^(sigma/2)F_epsilon^(1+sigma/beta).     (KRE3)

Consequently, for every initial law and t>0,

    E F_epsilon(Y_t,U_t)
      <=[(c_v/2)n^(sigma/2)(sigma/beta)t]^(-beta/sigma).
                                                               (KRE4)

The power `|U|^(2k)` is C2 because 2k>2, and `a|Y|^2` is smooth.
At each epsilon>0 all derivatives needed below are bounded. In
particular this choice avoids the singular spatial derivative of the
more naive potential `(|U|^2+a|Y|^(2/k))^(-beta/2)` when sigma>1.

## KRE2. Every frozen clock jump is nonpositive

Fix Y and an initial U_0 and write

    c=epsilon^(2k)+a|Y|^2,        H=c+|U|^(2k).

Let A_u be the projected interpolation covariance at bridge time u,
so `l^2 q I<=A_u<=L^2 q I`. Differentiating `F=H^(-beta/(2k))`
gives the following three contributions to its Ito drift:

    -(beta/2)|U|^(2k-2) H^(-beta/(2k)-1) tr A_u,

    -(beta/2)(2k-2)|U|^(2k-4)
                    H^(-beta/(2k)-1) U^T A_u U,

    +(beta/2)(beta+2k)|U|^(4k-4)
                    H^(-beta/(2k)-2) U^T A_u U.

The middle term is nonpositive. In the last term use
`U^T A_u U<=L^2 q |U|^2` and `|U|^(2k)<=H`. The first term is at
most the negative expression obtained from `tr A_u>=n l^2 q`.
By KRE1 their sum is at most

    -(beta n l^2 q/4)|U|^(2k-2)H^(-beta/(2k)-1).          (KRE5)

At U=0 this is interpreted by continuity; no singular derivative is
present in the original C2 function. The endpoint expectation of F
therefore never increases at any q. This sign applies to all omitted
clock sizes as well as to the retained ones.

## KRE3. A uniform decrement on one clock band

Write `R=H_epsilon(Y,U_0)^(1/(2k))` and retain

    R^2/n <= q <= 2R^2/n.                                (KRE6)

For every u in [1/2,1], the interpolating martingale satisfies

    E|U_u|^2 >= |U_0|^2+n l^2 q u >= (l^2/2)R^2,
    E|U_u|^2 <= |U_0|^2+n L^2 q u <=(1+2L^2)R^2.

Ito's formula for `|U|^4` yields

    E|U_u|^4
      <=|U_0|^4+2(n+2)L^2q u |U_0|^2
                                      +n(n+2)L^4q^2u^2
      <=K_4 R^4,
    K_4=1+12L^2+12L^4.                                  (KRE7)

These estimates use no large-jump fourth moment: the bridge is being
examined at one fixed finite clock mark q.

Set `m_0=l^2/2`. Paley--Zygmund applied to `|U_u|^2` shows

    P(|U_u|^2 >= (m_0/2)R^2) >= m_0^2/(4K_4).

Choose a finite structural M_0 so large that
`K_4/M_0^2<=m_0^2/(8K_4)`. The fourth-moment Markov bound then gives

    P((m_0/2)R^2 <= |U_u|^2 <= M_0 R^2)
                                  >=m_0^2/(8K_4)=:p_0.   (KRE8)

On that event, since `c<=R^(2k)`,

    |U_u|^(2k-2)H(Y,U_u)^(-beta/(2k)-1)
      >=(m_0/2)^(k-1)(1+M_0^k)^(-beta/(2k)-1)
                                             R^(-beta-2).

Integrating KRE5 over u in [1/2,1], using KRE8 and the lower bound on
q in KRE6, proves

    E F_after - F_before <=-b R^(-beta),                  (KRE9)

with a strictly positive structural b independent of n and the actual
row. All bridge times outside [1/2,1] contribute a nonpositive term.

The clock measure is `nu(dq)=c_(d,sigma)q^(-1-sigma/2)dq`.
Its mass on KRE6 is

    [c_(d,sigma)/(sigma/2)](1-2^(-sigma/2))
                                       n^(sigma/2)R^(-sigma).

Combining KRE9 with the sign at every other mark proves

    L_joint F_epsilon
        <=-c_v n^(sigma/2)R_epsilon^(-beta-sigma).        (KRE10)

The cutoff retains the entire selected band whenever
`epsilon^2>=n delta`, because R>=epsilon. Thus KRE10 also holds for
`L_joint^delta` under precisely that condition. Small q is integrable
by the bounded Hessian at fixed epsilon and the centered endpoint;
large q is integrable by boundedness of F.

## KRE4. Exact transport and the time estimate

Since `Y'=U`, the physical transport derivative is

    U.grad_Y F_epsilon
      =-(beta a/k)(Y.U)H_epsilon^(-beta/(2k)-1).

The inequalities `sqrt(a)|Y|<=R_epsilon^k` and `|U|<=R_epsilon`
give

    |U.grad_Y F_epsilon|
       <=(beta sqrt(a)/k)R_epsilon^(-beta-sigma).          (KRE11)

This holds for the complete interval 0<sigma<2. KRE2 absorbs it into
KRE10 and proves KRE3. The transport term is bounded for fixed
epsilon, so bounded-test Dynkin (or stopped Dynkin followed by bounded
convergence) applies. For `y(t)=E F_epsilon(Y_t,U_t)`, Jensen gives

    y'(t)<=-(c_v/2)n^(sigma/2)y(t)^(1+sigma/beta)

in the integral/distributional sense. Integration yields KRE4, after
discarding its favorable initial-value term.

## KRE5. Exact scope of the limit and of the spatial conclusion

For a finite cutoff, epsilon cannot be decreased to zero at fixed
delta: the positive no-clock-event probability can preserve a phase
diagonal. Along a weak endpoint limit as delta decreases, first keep
epsilon fixed, use KRE4 when `n delta<=epsilon^2`, pass the bounded
continuous test F_epsilon, and then decrease epsilon. This passes the
inverse-energy estimate to that endpoint limit. It does not identify
the martingale problem for a merely measurable row.

If an actual same-law common-clock construction is independently
proved, the same calculation applies directly to its predictable
joint kernel and gives the corresponding actual-law estimate. Nothing
in this note proves that construction.

Under a justified conditional iid replica realization, KRE4 controls
small balls of the conditional PHASE law in the anisotropic metric

    rho((x,v),(x',v'))
           =(|v-v'|^(2k)+a|x-x'|^2)^(1/(2k)).

Indeed, if N samples lie in one rho-ball of radius r around one of
them, their projected kinetic radius is at most C_N r. Markov's
inequality therefore bounds the (N-1)-st conditional ball-mass moment
by C r^beta. Jensen gives a conditional pair small-ball exponent
beta/(N-1), and a pair energy at every strictly smaller exponent.
The constants may depend on N and on the fixed positive physical time.

This does NOT bound a spatial ball independently of velocities. Even
when the X replicas coincide, their velocity spread can make
R_epsilon large. A velocity covering argument would need a phase
small-ball exponent exceeding d to leave any positive spatial power;
KRE1 supplies only

    beta/(N-1) < d l^2/(2L^2) <= d/2.

Thus the proved exponent cannot pay that covering cost. The singular-
base hyperplane condition concerns velocity disintegration at the same
physical position, which is an additional conditioning not present
in this estimate. No spatial absolute continuity, uniform
integrability, or exclusion of the immutable spatial label is claimed.
