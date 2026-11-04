# Additive time and phase positivity for native contacts

Date: 2026-11-04. Author: `/root/core_challenge`.
Abbreviation: ATP. Status: exact positivity and capped contact ledger.
This refines LSCN/BGD without paying the inward meeting geometry in IPC.

## ATP1. The AHB gauge splits as a sum

Use native time `s>=0`, put `p=1+sigma`, and fix

    beta>0,       M>max(2,beta),       0<alpha<min(beta,sigma)/8.

These are the unrestricted capped-barrier parameters. A separate
integrable weighted-barrier branch below instead uses IWB's parameters

    max(0,sigma-d)<beta<min(1,sigma),
    max(1,sigma)<M<d+beta.                                (ATP1a)

The positivity calculation is valid for either branch.

Define

    ell_alpha(s)=[1+log(2+s)](2+s)^(alpha/sigma),
    y=(x-sv)/(1+s),  Y=<y>, V=<v>, m=M-beta,
    Psi_hat=Y^M V^(-m)+V^beta.                            (ATP1)

The precise AHB3 range gauge can be bounded using

    R_AHB<=C[1+s^(1/sigma)+V+(|x|+sV+s)^(1/p)]
          <=C[(2+s)^(1/sigma)+Y+V].                      (ATP2)

For the second inequality, write `x=sv+(1+s)y`; the mixed term is
bounded by a constant times `(1+s)^(1/p)(Y+V)^(1/p)`, and weighted
Young's inequality bounds it by `(2+s)^(1/sigma)+Y+V`.
Also `Psi_hat>=c(Y+V)^beta`. Therefore the native range debit obeys

    Q_alpha(s,x,v)<=C[ell_alpha(s)+Psi_hat(s,x,v)].         (ATP3)

Indeed `log(2+R) R^alpha` splits into a constant multiple of its value
at the two summands of ATP2; the phase part is at most `C(Y+V)^beta`
uniformly for the displayed alpha range. All constants in ATP2--3
are independent of the time horizon. No product `ell_alpha Psi_hat`
is necessary here.

For one fixed sufficiently large K set

    u_i=W_i+K alpha[ell_alpha+Psi_hat],
    W_0=W, W_1=1-W.                                     (ATP4)

The two native deficits are globally positive, with

    u_i>=c K alpha[ell_alpha+Psi_hat].                    (ATP5)

For native classical realizations this assertion has the usual NCI
order: choose a fixed compact time/phase set and alpha, then take the
expanding classical index sufficiently large and its exterior diagonal
sufficiently slow. It does not posit one globally classical realization
on an infinite time strip.

## ATP2. Exact source and capped receiving ledger

The normalized barrier has

    T Psi_hat=-(M/(1+s)) chi Y^M V^(-m),
    chi=|y|^2/(1+|y|^2).                                 (ATP6)

For `F_i=-log u_i` the exact native identity is

    T F_i=L_(k_i)W_i/u_i-g_i/u_i
                 -K alpha ell_alpha'/u_i
                 -K alpha T Psi_hat/u_i.                 (ATP7)

Neither `L u_i` nor `L Psi_hat` is needed. This is essential when
`beta>=sigma` or `M-beta>=d`.

At a global quadratic velocity contact with Hessian at most `2b`,
the BGD finite-annulus argument applies with this additive barrier.
The same exact minimum combines the contact bound with the original
range bound. The time summand is constant on a velocity fiber; it
has zero centered difference. The result is

    T F_i >= -C b^(sigma/2)-C V^(-sigma)
         -theta_ell ell_alpha'/ell_alpha
         +theta_Psi (M/(1+s)) chi f - |g_i|/u_i,          (ATP8)

where

    theta_Psi=K alpha Psi_hat/u_i,
    theta_ell=K alpha ell_alpha/u_i,
    f=Y^M V^(-m)/Psi_hat.

Both nonnegative theta coefficients have a uniform upper bound, and

    theta_Psi<=C Psi_hat/(ell_alpha+Psi_hat),
    theta_ell<=C ell_alpha/(ell_alpha+Psi_hat).             (ATP9)

The receiving proof in the unrestricted branch is worth stating
explicitly. On marks below V,
the normalized second difference of the phase barrier is bounded by
`C[(|w|/V)^2+(|w|/(Y+V))^2+(|w|/(Y+V))^M]`; capped integration
costs `C V^(-sigma)`. The time term has no second difference. On
larger marks the original range bound, divided by ATP5, is at most
`C_gamma(1+|w|/V)^gamma`, where
`gamma=min(beta,sigma)/2<sigma`. Here `alpha<gamma/4`, so the original
factor `log r r^alpha` is bounded by `C_gamma r^gamma`; the logarithm
is not silently discarded while keeping the exponent alpha. The
remaining stable tail is finite and costs the same power
`V^(-sigma)`. This is the BGD minimum argument, not the integral of
an artificial divergent barrier generator. In this capped branch the
factor `theta_Psi` CANNOT simply be inserted in front of the exterior
`V^(-sigma)` cost: a cap of `theta_Psi` times a divergent power does
not have an integral linear in `theta_Psi` as that factor tends to zero.

In the integrable branch ATP1a, IWB's absolute stable bound for the
normalized invariant barrier is available uniformly in s:

    integral |delta_w^2 Psi_hat| nu(dw)
                                  <=C Psi_hat V^(-sigma).

Here the numerator order `M>sigma` and the receiver singularity
`M-beta<d` are exactly the conditions used in IWB. The usual finite
generator contact calculation is then legitimate, and strengthens
ATP8 to

    T F_i >= -C b^(sigma/2)-C theta_Psi V^(-sigma)
         -theta_ell ell_alpha'/ell_alpha
         +theta_Psi (M/(1+s)) chi f - |g_i|/u_i.          (ATP8i)

Only this integrable branch will use the vanishing phase-source
fraction in ATP4.

## ATP3. Genuine fixed-alpha future coercivity

From ATP5,

    F_0+F_1<=2 log(1/alpha)-2 log ell_alpha(s)+C.           (ATP10)

Consequently for ANY contact penalty P bounded below uniformly in s,
the paired score `F_0+F_1-P` tends to minus infinity as `s->infinity`
at every fixed alpha. The same conclusion for the logarithm of the
sum is

    -log(u_0+u_1)-P<=log(1/alpha)-log ell_alpha(s)+C.

For the inward increasing spatial penalty `+C R^a` and nonnegative
velocity penalty in IPC, this removes a future maximum at infinity
at the level of the exact native limiting profile. A proposed proof
still has to locate the maximum in a finite strip, then choose the
native classical index for THAT strip before using classical contact
identities. No interchange of an infinite classical-index limit and
the future-time supremum is asserted.

This is a real difference from adding a negative spatial logarithm:
there is no positive `C_0 log R` reward in the score to defeat ATP10.
It is also a different issue from IPC's unpaid upper-speed and
meeting-face transport terms. Those remain unpaid.

## ATP4. The cheap characteristic source still has a definite scale

In the integrable branch ATP1a, on `x=sv` at a fixed velocity scale V,
one has `Y=1` and
`Psi_hat` comparable to `V^beta`. The phase-source debit in ATP8 is
in ATP8i is then bounded by

    C V^(-sigma) min(1,V^beta/ell_alpha(s)).                (ATP11)

Thus the additive barrier eventually reduces the old constant
`V^(-sigma)` debit. It does not make it integrably small in future
time at the exponents required here: for fixed V and small alpha,
ATP11 decays only like `s^(-alpha/sigma)/log s`.

For a possible moving velocity scale `V(s)~s^r`, the regime
`V^beta<<ell_alpha` requires `r beta<=alpha/sigma` (up to logarithms).
In that regime the best power decay in ATP11 has exponent
`r(sigma-beta)+alpha/sigma`, which is at most `alpha/beta<1`.
Hence this low-phase-weight regime alone cannot
dominate a radial transport gain of order `1/s` on all large times.
In the other regime one must pay the usual `V^(-sigma)` debit and
the moving-center derivative. ATP does not hide either cost.

The useful new interface is therefore ATP8--10: a sum barrier, its
exact decreasing phase fraction in the integrable branch, and genuine fixed-alpha future
coercivity for bounded-below paired penalties. A closing contact
argument would still need a different treatment of the spatial
meeting and the moving-center error.
