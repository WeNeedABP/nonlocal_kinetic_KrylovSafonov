# A sharpness diagnostic for the supergeometric flatness recursion

Date: 2026-10-26. Author: `/root/alternative_analysis/flatness_independent`.
Status: elementary written construction; author checked.
This is a scalar-modulus example, not a kinetic solution or target
counterexample. It identifies what the comparison recurrence alone can prove.

## SGR1. A continuous concave modulus with a fixed macroscopic gap

Fix q>1, `0<epsilon<1/4`, and `L>=max(2,1/log q)`. For
`0<=u<=e^(-1)` define

    omega_L(0)=0,
    omega_L(u)=epsilon exp(L) u,                  0<u<=exp(-L),
    omega_L(u)=min{1, epsilon[1+log_q(L/log(1/u))]},
                                                  exp(-L)<=u<=exp(-1).

The two pieces agree at exp(-L). The function is nonnegative, continuous,
nondecreasing and concave on its domain. Its Lipschitz constant is at most
`epsilon exp(L)`.

Indeed, the logarithmic branch before saturation has derivative

    epsilon / [(log q) u log(1/u)]

and second derivative

    epsilon [1-log(1/u)]
      / [(log q) u^2 (log(1/u))^2] <=0.

At u=exp(-L) its right derivative is
`epsilon exp(L)/(L log q)`, at most the left derivative. At saturation
the derivative decreases to zero. Thus the joins preserve concavity.

If `L>=q^(1/epsilon-1)`, then `omega_L(exp(-1))=1`. Its value at zero
remains zero; all derivatives needed for a finite Lipschitz bound are
finite for each fixed L.

## SGR2. The same one-step loss permits this modulus

For every `0<u<=exp(-1)`,

    omega_L(u) <= omega_L(u^q)+2epsilon.                  (SGR2.1)

To verify it, write `s=log(1/u)>=1`.

- If s>=L, both values lie in the linear branch. Their difference is at
  most omega_L(u)<=epsilon.
- If L/q<=s<=L, the value at u is at most 2epsilon before saturation,
  while omega_L(u^q)>=0.
- If s<L/q, both unsaturated logarithmic values differ exactly by
  epsilon, because replacing u by u^q replaces s by qs. Taking the
  minimum with one cannot increase this difference.

This proves (SGR2.1). The positive error term `C N R^beta` in SGF4 is
unnecessary for the example. The coefficient in `R_next=8R^q` is removed
by the exact normalization `u=A R`, `A=8^(1/(q-1))`, because
`A R_next=(A R)^q`.

## SGR3. Exact scope of the obstruction

Choose `L=q^(1/epsilon)` for small epsilon. Then omega_L has macroscopic
value one, satisfies (SGR2.1) with a vanishing per-stage error, and has
Lipschitz constant

    D=epsilon exp(q^(1/epsilon)).

Thus

    epsilon log log(e^e+D/epsilon)

stays bounded above and below by positive constants depending on q.
Consequently a derivative-free modulus tending to zero with epsilon
cannot follow solely from boundedness, continuity/Lipschitz regularity
for each individual function, and the supergeometric comparison
recurrence with an O(epsilon) cost at every stage. Additional structure
must make the repeated cost summable or independently exclude this
complexity.

This construction concerns an abstract scalar modulus. It does not show
that any function realizing it satisfies all SGF comparisons, let alone
the kinetic equation, ellipticity, or the uniform fiber-flatness premise.
It therefore does not refute SGF1, derivative-free flatness, or the target.
