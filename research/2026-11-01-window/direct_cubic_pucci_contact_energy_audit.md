# Independent audit of the common cubic contact energy

Date: 2026-11-02. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_cubic_pucci_contact_energy.md`, frozen blob
`eef39bc3d86bb5c793728710a8800b61886cf139`.
Verdict: PASS for the exact contact inequality and its stated scope.
The receiving-volume estimate does not yet prove contact relocation
or oscillation decay.

## CCA1. Chain identity and both favorable energy signs

Expanding the cubic gives exactly

    Phi(a')-Phi(a)-Phi'(a)(a'-a)
          =epsilon(a'-a)^2(a'+2a).

For |a'|<=1 and a>=3/4, the last factor is at least one-half.
For a<=-3/4 it is at most minus one-half. The chain remainder is
absolutely integrable: the square increment is O(|w|^2) at a
classical source and uniformly bounded at the stable tail.

The exact identity is `Tg-Lg=Phi'(f)h-integral R K`. Consequently
the high-base residual is bounded ABOVE by
`(1+3epsilon)|h|-(epsilon/2)Gamma`, while the low-base residual is
bounded BELOW by its opposite-sign counterpart. Subtracting the low
equation from the high equation therefore pays BOTH energies.

## CCA2. Reconstruction of the contact sign

At a maximum of `g0-g1-P` over a backward time interval, including
its terminal face,

    partial_t g0-partial_t g1>=partial_t P,
    grad_(x0)g0=grad_(x0)P,
    -grad_(x1)g1=grad_(x1)P.

Thus `Tg0-Tg1>=T_pair P`, with precisely the T_pair in CCE4.
The corresponding velocity derivatives match the original separate
coordinate compensators. Integrating the global receiving contact
inequality against any exact-marginal joint Levy measure gives

    L_(K0)g0-L_(K1)g1<=L_Pi P.

Combining these two inequalities with CCA1 proves

    0<=(L_Pi-T_pair)P+2(1+3epsilon)H
                                    -(epsilon/2)(Gamma0+Gamma1).

This is the candidate's revised sign. At a cost `F(Y,W)` with
`Y=x0-x1`, `W=v1-v0`, the negative pair transport contributes
`+W.grad_Y F`, agreeing with the inherited DCB convention.

Every localization term must remain in P until its derivatives and
full receiving tails are paid. The current source does exactly this.

## CCA3. Essential bounds and the selected-row qualification

At ordinary bases where the actual equation and source bound hold,
the energies are those of the true actual rows. If one uses the
essential-norm repair at an exceptional contact base, its rows may
instead be the admissible selected rows from the continuous extremal
envelope. The same row must be used in its operator and energy.

Here is a direct justification that the energy survives that repair.
First use the inherited separated-tail velocity cutoff G, so its
equation has a structural bounded error in the contact core. Put
g=Phi(G). In the high region consider

    sup_K [L_K g-(epsilon/2)Gamma_K(G)],

and in the low region consider

    inf_K [L_K g+(epsilon/2)Gamma_K(G)].

Both extremal quantities are continuous in the base: their symmetrized
integrands have uniform quadratic small-mark bounds and bounded
integrable tails. The corresponding almost-everywhere differential
inequalities therefore hold everywhere. Choosing the extremal even
row at the contact proves CCE4 with these selected rows. They still
dominate lambda times the full baseline square-increment integral.
The cutoff changes an original-f energy only on the separated tail,
which has a structural bounded cost. This is the same localization
scope as DCB, not a claim about the value of an arbitrary original
coefficient representative at an exceptional base.

## CCA4. What the energy does and does not supply

The mean-value bound `|delta g|<=(1+3epsilon)|delta f|`, followed by
`a^2+b^2>=(a-b)^2/2`, proves CCE5. Keeping the separate squares is
strictly stronger than keeping only the paired gap square.
The annular lower floor immediately proves CCE6 and its Chebyshev
receiving-volume conclusion.

The final small-amplitude scaling statement has the correct scope:
a paired gap square of size `A^2 rho^(2alpha)` has rate
`rho^(-sigma)`, whereas a cost increment is linear in
`A rho^alpha`. This quadratic replacement cannot automatically reverse
a leading linear barrier obstruction. Separate common-mode energies
remain additional solution information and are not excluded by the
linear metric-contact duality in the companion note.

No estimate here guarantees favorable transport orientation at an
actual maximizing contact. That geometric step remains load-bearing.
